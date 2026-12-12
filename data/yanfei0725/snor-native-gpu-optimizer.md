# yanfei0725/SNOR-Native-GPU-Optimizer

## Resumen

SNOR (Native GPU Optimizer Runtime) es un runtime de optimizacion para entrenamiento de redes neuronales que ejecuta toda la matematica del optimizador en kernels nativos de GPU (HIP para ROCm, CUDA para NVIDIA), dejando Python unicamente como capa de pegamento. Lo desarrolla el usuario yanfei0725 y se publica como un paquete independiente que depende solo de PyTorch mas un backend compilado, con un tamano total inferior a 1 MB incluyendo los kernels precompilados. No es un modelo de lenguaje: es una infraestructura de entrenamiento que puede importarse desde cualquier script de PyTorch.

El proyecto implementa dos formulas bajo el mismo runtime: la formula nativa de Adafactor (con escalares residentes en dispositivo, sin sincronizacion GPU-CPU por parametro) y la formula BLAPO (Block-Local Adaptive Preconditioned Optimizer), derivada de un documento interno del autor denominado SGAO-R4. La propuesta de valor es reducir el tiempo por paso y la memoria pico durante el entrenamiento mediante estadisticas de bloque duales, correccion de sesgo compartida por grupo, eliminacion de tensores temporales FP32 de tamano completo y un motor de norma incremental (INE) que evita recalcular el RMS de grupo escaneando todos los pesos en cada paso.

La relevancia actual reside en que las ganancias declaradas son sustanciales y se miden sobre modelos reales: en un modelo completo de 3.490.451.583 parametros sobre una RX 7900 XT con ROCm 7.1 se reporta una reduccion del 47,9-49,8 % en tiempo por paso y de 18,41 a 12,86 GB de memoria pico; en un backbone de video WAN2.2 TI2V-5B se reporta una reduccion del 79,8-81,3 %. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de optimizacion con kernels nativos HIP/CUDA; no es un modelo neuronal |
| Parametros totales | No aplica (el paquete completo ocupa menos de 1 MB) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica; politica de precision interna: BF16 para pesos de computo y diagnostico, FP32 para pesos maestros, gradientes, acumulacion, correccion de sesgo y aritmetica de actualizacion, BF16 para almacenamiento de `v_raw`, `update_rms` y `raw_energy`, INT32/INT64 para indices y punteros de descriptores |
| Idiomas soportados | No disponible (documentacion en ingles y chino) |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuye como paquete Python con backend compilado (DLL) y kernels precompilados |

## Arquitectura y entrenamiento

SNOR no es un transformer ni un modelo generativo: es un optimizador. Su diseno se apoya en cuatro decisiones tecnicas. Primero, toda la matematica del optimizador se ejecuta en kernels nativos HIP o CUDA, de modo que Python solo construye descriptores estaticos una vez e invoca una unica llamada FFI por paso. Segundo, calcula estadisticas de bloque duales en una sola pasada: `v_opt` a partir de gradientes recortados y `v_raw` a partir de gradientes sin recortar, con correccion de sesgo compartida por grupo (sin perdida, porque beta es identica dentro de un grupo). Tercero, elimina los tensores temporales FP32 de tamano completo: el gradiente recortado, la actualizacion precondicionada, el delta de actualizacion y los intermedios de decaimiento se calculan en registros, lo que una auditoria de ISA GCN verifica con `private_segment_fixed_size=0`, nueve instrucciones `v_fma_f32` y sin derrame a scratch. Cuarto, reduce el estado a un layout AoSoA para `v_opt`/`v_raw`/`T` (12 bytes por bloque) y `d_opt`/`d_raw` por grupo.

Entre las innovaciones destacables figuran la eliminacion del arranque en frio (plan anticipado, arena de memoria y calentamiento aislado, que reducen T1 de 853 ms a 150 ms) y el motor de norma incremental (INE) de la version v5: el RMS de grupo ya no se recalcula escaneando todos los pesos en cada paso, sino que el kernel de actualizacion acumula `w_new^2` tras el redondeo de tipo mientras escribe los pesos, y una reduccion por capas acotada produce el `S_g` exacto para el paso siguiente. Segun la model card, esto elimina el kernel dominante (253 ms de un paso URSA de 291 ms) y lo comparten BLAPO-S y BLAPO-L; `SNOR_INE=0` revierte al comportamiento v4. No se documentan datos de entrenamiento, numero de tokens ni uso de RLHF/DPO, porque no aplica a un optimizador.

## Capacidades

- Optimizacion de entrenamiento con dos formulas intercambiables bajo el mismo runtime: Adafactor nativo y BLAPO.
- Ejecucion nativa en GPU mediante kernels HIP (ROCm) y CUDA, con Python como capa de pegamento y una sola llamada FFI por paso.
- Calculo de estadisticas de bloque duales (`v_opt` y `v_raw`) en una unica pasada.
- Correccion de sesgo compartida por grupo sin perdida de precision.
- Aritmetica en registros sin tensores temporales FP32 de tamano completo, verificado por auditoria de ISA GCN.
- Motor de norma incremental (INE) que evita el escaneo completo de pesos por paso, con conmutador de retroceso `SNOR_INE=0`.
- Eliminacion del arranque en frio mediante plan anticipado, arena de memoria y calentamiento aislado.
- Integracion directa en scripts de PyTorch mediante `from snor import BLAPO` y activacion por variable de entorno en el entrenador NextGen (`PYRAGATE_NG_R4_BLAPO=1`).
- Ruta de paridad en Python forzable con `SNOR_R4_NATIVE=0` para comparar contra la referencia.
- No dispone de generacion de texto, vision, audio, tool calling ni razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Ajuste fino completo de modelos de varios miles de millones de parametros en GPU de consumo: la model card demuestra un finetune completo de 5B sobre una RX 7900 XT con pico de 21,82 GB, lo que permite entrenar modelos que con Adafactor nativo quedarian fuera del presupuesto de VRAM de la tarjeta.
- Entrenamiento de backbones de video (WAN2.2 TI2V-5B): el runtime reduce el coste por paso de 4,605 s a 0,861 s en el primer orden, lo que hace viable iterar sobre modelos de difusion de video en hardware de gama alta de consumo.
- Reduccion de coste en clústeres de entrenamiento: con un 47,9-49,8 % menos de tiempo por paso en un modelo de 3,49B, el mismo presupuesto de GPU-hours produce aproximadamente el doble de pasos, lo que se traduce directamente en ahorro de factura cloud.
- Entrenamiento con presupuesto de memoria ajustado: la reduccion de 18,41 a 12,86 GB de pico en el modelo de 3,49B permite aumentar el tamano de batch o la longitud de secuencia sin cambiar de hardware.
- Integracion en pipelines de investigacion existentes: al depender solo de PyTorch y exponer una API compatible con `torch.optim`, puede sustituir al optimizador de un script de entrenamiento cambiando una linea y sin reescribir el bucle de entrenamiento.
- Experimentacion con optimizadores precondicionados por bloques: la ruta de paridad en Python (`SNOR_R4_NATIVE=0`) permite validar la equivalencia numerica frente a la implementacion de referencia antes de desplegar la ruta nativa en produccion.
- Portabilidad entre ecosistemas AMD y NVIDIA: el mismo runtime cubre ROCm/HIP y CUDA, lo que simplifica mantener una unica base de codigo de entrenamiento en entornos heterogeneos.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan Adafactor nativo frente a SNOR con la formula BLAPO, con la misma semilla, forma y acumulacion, y mediana de pasos interiores en dos ordenes.

Modelo `NextGenDualStrand` a ancho completo, 3.490.451.583 parametros, forma `(2,16,9,16,16)`, GPU RX 7900 XT, ROCm 7.1, Windows:

| Orden | Adafactor nativo | SNOR (formula BLAPO) | Aceleracion | Memoria pico |
|---|---|---|---|---|
| 1 | 3,251 s/paso | 1,632 s/paso | -49,8 % | 18,41 a 12,89 GB |
| 2 (limpio) | 3,343 s/paso | 1,741 s/paso | -47,9 % | 18,41 a 12,86 GB |

La trayectoria de perdida esta alineada, con una diferencia absoluta maxima de 0,0002 sobre 18 puntos registrados.

Backbone de video WAN2.2 TI2V-5B, pesos `Wan5B_fastwan_m85.safetensors` (5.000B parametros, 825 tensores), 24 pasos, doble orden:

| Orden | Adafactor nativo | SNOR (formula BLAPO) | Aceleracion | Memoria pico |
|---|---|---|---|---|
| 1 | 4,605 s/paso | 0,861 s/paso | -81,3 % | 21,55 a 21,82 GB |
| 2 | 2,839 s/paso | 0,574 s/paso | -79,8 % | 22,10 a 22,09 GB |

En este segundo caso ambas ramas son deterministas entre ordenes y las perdidas se mantienen finitas, con una diferencia absoluta maxima de 0,0902 entre las dos formulas distintas; la model card advierte explicitamente que las diferencias de un solo paso no son evidencia de convergencia. En el finetune completo de 5B el equipo queda cerca del techo de VRAM (unos 22 GB sobre 21,5 GB de memoria de dispositivo, gestionado por reutilizacion del asignador). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el consumo depende del modelo que se entrene, no del optimizador. Como referencia, la memoria pico medida es de 12,86 GB para un modelo de 3,49B y de 21,82 GB para un finetune completo de 5B.
- GPU recomendadas: RX 7900 XT (ROCm 7.1, Windows) es la plataforma de las mediciones publicadas; el backend CUDA esta en reescritura de correccion a nivel de codigo fuente segun la model card, por lo que la madurez en NVIDIA debe validarse.
- Cabe en GPU de consumo: si, segun las mediciones sobre RX 7900 XT con modelos de 3,49B y 5B.
- Opciones de despliegue: importacion directa como paquete Python (`from snor import BLAPO`) dentro de scripts de PyTorch; integracion en el entrenador NextGen mediante `PYRAGATE_NG_R4_BLAPO=1`; ruta de paridad en Python con `SNOR_R4_NATIVE=0`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un optimizador.
- Latencia y throughput: 1,632 s/paso frente a 3,251 s/paso en el modelo de 3,49B (orden 1) y 0,861 s/paso frente a 4,605 s/paso en el backbone de 5B (orden 1). El arranque en frio se reduce de 853 ms a 150 ms con la eliminacion de cold start.

## Comparativa con modelos similares

| Optimizador | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SNOR (formula BLAPO) | No aplica | No aplica | 1,632 s/paso en 3,49B; 0,861 s/paso en 5B | No disponible | Hugging Face, 0 descargas |
| Adafactor nativo (`torch.optim.Adafactor`) | No aplica | No aplica | 3,251 s/paso en 3,49B; 4,605 s/paso en 5B | BSD (PyTorch) | Incluido en PyTorch |
| AdamW (`torch.optim.AdamW`) | No aplica | No aplica | No disponible en la informacion proporcionada | BSD (PyTorch) | Incluido en PyTorch |

La comparativa se limita a los datos publicados por el autor; no se dispone de mediciones independientes de SNOR frente a AdamW, Lion, Sophia u otros optimizadores adaptativos.

## Limitaciones y advertencias

- Proyecto con 0 descargas y 0 likes en Hugging Face: no hay validacion independiente de las cifras publicadas, que proceden exclusivamente del autor.
- Licencia no declarada: no puede asumirse permiso de uso comercial, redistribucion ni modificacion sin consultar al autor.
- El backend CUDA se describe en la model card como una reescritura de correccion a nivel de codigo fuente tras un primer port que "no era lento, era" (texto truncado en la informacion disponible); la madurez y correccion del camino NVIDIA deben validarse antes de usarlo en produccion.
- Las mediciones se realizaron en una unica plataforma (RX 7900 XT, ROCm 7.1, Windows); el rendimiento en otras GPU, sistemas operativos o versiones de ROCm/CUDA puede diferir.
- En el test de WAN2.2 se sustituyeron Conv3d/MIOpen y flash-attn por equivalentes matematicos (`unfold+Linear` y SDPA) porque ROCm no dispone de esos kernels; la equivalencia se verifico con una diferencia de aproximadamente 1,5e-6, pero el escenario no es identico al de producción en NVIDIA.
- La diferencia de perdida de 0,0902 entre formulas en el test de 5B no constituye evidencia de convergencia, segun advierte la propia model card.
- El finetune completo de 5B opera al limite de VRAM (22 GB sobre 21,5 GB), lo que deja poco margen para variaciones de batch o secuencia.
- Depende de un backend compilado (DLL) especifico de plataforma; la portabilidad real exige recompilar kernels para cada combinacion de GPU y sistema operativo.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni capacidades multilingues, por lo que no debe evaluarse con los criterios habituales de un LLM.
- Riesgo de sesgo y alucinacion: no aplica en el sentido habitual, pero si existe riesgo de que las ganancias de rendimiento no se reproduzcan en otras cargas de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/yanfei0725/SNOR-Native-GPU-Optimizer
- Documentacion del motor de norma incremental: `docs/INCREMENTAL_NORM_ENGINE.md` (referenciada en la model card, no se proporciona URL directa)
- Repositorio de figuras: `figures/` dentro del repositorio de Hugging Face (fig1 a fig10)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
