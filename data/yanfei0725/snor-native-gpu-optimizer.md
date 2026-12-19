# yanfei0725/SNOR-Native-GPU-Optimizer

## Resumen

SNOR (Native GPU Optimizer Runtime) es un runtime de optimizacion para entrenamiento en GPU desarrollado por el usuario yanfei0725. No es un modelo de lenguaje ni una red neuronal entrenada, sino una libreria de software (menor de 1 MB, incluyendo kernels precompilados) que implementa y ejecuta en kernels nativos HIP/CUDA la formula BLAPO (Block-Local Adaptive Preconditioned Optimizer), derivada del documento SGAO-R4 del autor. Su dependencia se limita a PyTorch mas un backend compilado, por lo que puede importarse desde cualquier script de entrenamiento.

El proyecto es relevante porque ataca un cuello de botella concreto del entrenamiento: el coste de tiempo y memoria del paso del optimizador. Segun las mediciones del autor sobre un modelo NextGenDualStrand de 3.490.451.583 parametros en una RX 7900 XT con ROCm 7.1, sustituir el Adafactor nativo por SNOR con la formula BLAPO reduce el tiempo por paso entre un 47,9 % y un 49,8 % y el pico de memoria de 18,41 GB a 12,86-12,89 GB, con una trayectoria de perdida alineada (diferencia absoluta maxima de 0,0002 en 18 puntos registrados).

El repositorio de Hugging Face asociado no contiene pesos ni una model card de un modelo entrenado: el README describe la arquitectura interna del runtime, sus politicas de precision y sus mediciones. La ficha se redacta, por tanto, como ficha tecnica de una herramienta de entrenamiento, indicando "no disponible" en los campos propios de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (runtime de optimizacion en kernels nativos HIP/CUDA; no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica; politica de precision interna: BF16 para pesos de computo y diagnosticos, FP32 para pesos maestros, gradientes, acumulacion, correccion de sesgo, parciales de reduccion y aritmetica de actualizacion; BF16 en almacenamiento para `v_raw`, `update_rms` y `raw_energy`; INT32/INT64 para indices y punteros de descriptores |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el proyecto distribuye codigo y kernels; el README menciona un checkpoint de prueba `Wan5B_fastwan_m85.safetensors` de 5.000 millones de parametros y 825 tensores, usado solo como banco de pruebas) |

## Arquitectura y entrenamiento

SNOR es un runtime de optimizacion escrito en Python como capa de pegamento y en kernels HIP/CUDA nativos para toda la aritmetica del optimizador. La capa Python construye descriptores estaticos una sola vez e invoca una unica llamada FFI por paso. Implementa dos rutas: SNORAdafactor, que ejecuta la formula estandar de `torch.optim.Adafactor` con escalares residentes en dispositivo (sin sincronizacion GPU-CPU por parametro), y la ruta BLAPO (clase `BLAPO` en `snor/r4_blapo.py`), una formula de precondicionamiento adaptativo por bloques.

Las innovaciones tecnicas que el README detalla son: estadisticas de bloque duales (`v_opt` a partir de gradientes recortados y `v_raw` a partir de gradientes sin recortar) calculadas en una sola pasada; correccion de sesgo compartida por grupo (sin perdida, ya que beta es identico dentro del grupo); eliminacion de tensores temporales FP32 de tamano completo, con gradiente recortado, actualizacion precondicionada, delta de actualizacion e intermedios de decaimiento calculados en registros (auditoria de ISA GCN con `private_segment_fixed_size=0`, 9 instrucciones `v_fma_f32` y sin spill a memoria scratch); layout de estado reducido AoSoA para `v_opt/v_raw/T` (12 B por bloque); eliminacion del arranque en frio mediante plan ansioso, arena de memoria y calentamiento aislado, que reduce T1 de 853 ms a 150 ms; y el Incremental Norm Engine (INE) de la version v5, que acumula `w_new^2` durante la escritura de pesos y produce la reduccion exacta `S_g` para el paso siguiente, eliminando el kernel dominante (253 ms de un paso URSA de 291 ms). `SNOR_INE=0` revierte a v4. La politica SRUA mantiene solo un residual de cuantizacion FP32 de 4 bytes por puerta registrada en lugar de un maestro FP32 completo, de modo que `w_eff = FP32(w) + r` acumula de forma continua mientras la pasada forward sigue leyendo BF16.

Las mediciones publicadas son comparativas de entrenamiento, no de un modelo entrenado: sobre NextGenDualStrand de 3.490.451.583 parametros con forma `(2,16,9,16,16)` se registran 3,251 s/paso con Adafactor nativo frente a 1,632 s/paso con SNOR (formula BLAPO) en el orden 1 (-49,8 %), y 3,343 frente a 1,741 s/paso en el orden 2 (-47,9 %). Sobre el teacher WAN2.2 TI2V-5B (`Wan5B_fastwan_m85.safetensors`, 5.000 millones de parametros, 825 tensores, con sustitucion de Conv3d por `unfold+Linear` verificado con diferencia de ~1,5e-6 y fallback SDPA de atencion), se registran 4,605 frente a 0,861 s/paso (-81,3 %) en el orden 1 y 2,839 frente a 0,574 s/paso (-79,8 %) en el orden 2, en 24 pasos y con perdidas finitas (diferencia absoluta maxima de 0,0902 entre formulas, que el autor aclara que no es evidencia de convergencia).

## Capacidades

- Ejecucion de pasos de optimizador en GPU con kernels nativos HIP/CUDA, sin sincronizacion GPU-CPU por parametro.
- Dos rutas de formula intercambiables: Adafactor nativo (SNORAdafactor) y BLAPO (Block-Local Adaptive Preconditioned Optimizer).
- Estadisticas de bloque duales (`v_opt` y `v_raw`) en una sola pasada y correccion de sesgo compartida por grupo.
- Calculo en registros sin tensores temporales FP32 de tamano completo, con reduccion del estado almacenado (12 B por bloque en layout AoSoA).
- Incremental Norm Engine (INE) para evitar el recalculo de la norma RMS de grupo en cada paso; desactivable con `SNOR_INE=0`.
- Politica SRUA de acumulacion de residual FP32 por puerta pequena en BF16, para evitar el congelamiento por redondeo de actualizaciones sub-ULP.
- Importable desde cualquier script de PyTorch, con dependencia unica de PyTorch y el backend compilado.
- Soporte de backend ROCm/HIP (probado en RX 7900 XT con ROCm 7.1 en Windows) y CUDA, segun el README.
- No es un modelo generativo: no ofrece generacion de texto, codigo, razonamiento, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Ajuste fino completo de modelos grandes con presupuesto de VRAM ajustado: en el caso WAN2.2 TI2V-5B el pico se mantiene en ~22 GB sobre una GPU de 21,5 GB de memoria de dispositivo gracias a la reutilizacion del allocator, lo que permite ejecutar el entrenamiento en una unica tarjeta consumer de gama alta.
- Reduccion del tiempo de pared en entrenamientos largos: la mejora medida del 47,9 % al 49,8 % por paso sobre un modelo de 3.490 millones de parametros se traduce directamente en menos horas de GPU para el mismo numero de pasos.
- Entrenamiento de modelos de difusion de video: el banco de pruebas con el teacher WAN2.2 TI2V-5B muestra reducciones del 79,8 % al 81,3 % por paso en un backbone real con forward y backward reales.
- Integracion en scripts de PyTorch existentes: al ser una libreria importable con dependencia unica de PyTorch y backend compilado, se sustituye el optimizador sin cambiar el resto del pipeline de entrenamiento.
- Diagnostico y telemetria de entrenamiento: el runtime mantiene `v_raw`, `update_rms` y `raw_energy` en BF16 con EMA acumulada en FP32, lo que permite monitorizar la dinamica del optimizador sin coste adicional de memoria.
- Reduccion de costes en infraestructura de entrenamiento: el menor pico de memoria (18,41 GB a 12,86-12,89 GB en el modelo de 3.490 millones de parametros) permite usar lotes mayores o GPUs de menor capacidad para el mismo trabajo.
- Reproduccion de experimentos de investigacion: el README documenta que ambas ramas son deterministas entre ordenes y usa semilla, forma y acumulacion identicas, lo que facilita la comparacion controlada de formulas de optimizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de un modelo en la informacion disponible. Las mediciones publicadas son de rendimiento del optimizador:

| Escenario | Orden | Adafactor nativo | SNOR (formula BLAPO) | Mejora | Pico de memoria |
|---|---|---|---|---|---|
| NextGenDualStrand, 3.490.451.583 parametros, RX 7900 XT, ROCm 7.1 | 1 | 3,251 s/paso | 1,632 s/paso | -49,8 % | 18,41 a 12,89 GB |
| NextGenDualStrand, 3.490.451.583 parametros, RX 7900 XT, ROCm 7.1 | 2 (limpio) | 3,343 s/paso | 1,741 s/paso | -47,9 % | 18,41 a 12,86 GB |
| Teacher WAN2.2 TI2V-5B, 5.000 millones de parametros, 825 tensores | 1 | 4,605 s/paso | 0,861 s/paso | -81,3 % | 21,55 a 21,82 GB |
| Teacher WAN2.2 TI2V-5B, 5.000 millones de parametros, 825 tensores | 2 | 2,839 s/paso | 0,574 s/paso | -79,8 % | 22,10 a 22,09 GB |

Condiciones declaradas: unica variable el optimizador, misma semilla, forma y acumulacion, mediana de pasos interiores, dos ordenes. En el caso NextGenDualStrand la trayectoria de perdida se alinea con diferencia absoluta maxima de 0,0002 en 18 puntos registrados. En el caso WAN2.2 se ejecutaron 24 pasos con perdidas finitas y diferencia absoluta maxima de 0,0902 entre las dos formulas, que el autor aclara que no constituye evidencia de convergencia. El INE elimina un kernel de 253 ms dentro de un paso URSA de 291 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el runtime se usa en entrenamiento. En los bancos de prueba el pico de memoria es de 12,86-12,89 GB para el modelo de 3.490 millones de parametros y de ~22 GB para el teacher de 5.000 millones de parametros.
- GPU recomendadas: el README solo documenta pruebas en una AMD RX 7900 XT con ROCm 7.1 sobre Windows. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun la medicion en RX 7900 XT; en el caso de 5.000 millones de parametros el equipo queda cerca del techo de VRAM (~22 GB sobre 21,5 GB de memoria de dispositivo, resuelto por reutilizacion del allocator).
- Opciones de despliegue: importacion directa desde PyTorch con backend HIP/CUDA compilado. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un optimizador.
- Latencia y throughput: los tiempos por paso medidos son 1,632-1,741 s/paso (NextGenDualStrand) y 0,574-0,861 s/paso (WAN2.2 TI2V-5B) con SNOR, frente a 2,839-4,605 s/paso con Adafactor nativo. El arranque en frio T1 baja de 853 ms a 150 ms.

## Comparativa con modelos similares

No disponible. El artefacto es un runtime de optimizacion, no un modelo, y la informacion proporcionada no incluye comparativas con otras librerias de optimizacion (por ejemplo, implementaciones de Adafactor, AdamW fusionado o Lion). La unica comparativa interna es SNOR con la formula BLAPO frente a Adafactor nativo, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0 descargas, 0 likes y un tamano de 0,0 GB; no hay evidencia de adopcion ni de revision externa.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- Las mediciones provienen de un unico entorno (RX 7900 XT, ROCm 7.1, Windows) y de un unico autor; no hay resultados en CUDA ni en GPUs NVIDIA.
- El banco de pruebas WAN2.2 sustituye Conv3d por `unfold+Linear` y usa el fallback SDPA de atencion porque ROCm carece de kernel Conv3d/MIOpen y de flash-attn, por lo que el rendimiento en el stack original puede diferir.
- La diferencia de perdida de 0,0902 entre formulas en el caso WAN2.2 no es evidencia de convergencia, segun el propio autor; la alineacion de 0,0002 se refiere solo al caso NextGenDualStrand y a 18 puntos registrados.
- En el caso de 5.000 millones de parametros el equipo opera al limite de VRAM (~22 GB sobre 21,5 GB de memoria de dispositivo), lo que deja poco margen para cambios de configuracion.
- El README advierte de que las puertas escalares pequenas en BF16 (por ejemplo `s_gain`, `r_gain`, `h_gain`) pierden actualizaciones sub-ULP por redondeo y se congelan tras el calentamiento del umbral (0 de 7 puertas cambiando en 100 pasos); SRUA lo mitiga con un residual FP32 de 4 bytes por puerta, no con un maestro FP32 completo.
- La nomenclatura debe respetarse: SNOR es el runtime y BLAPO la formula; el README pide no usar "SNOR-BLAPO" como nombre de producto separado.
- No hay informacion sobre sesgos, alucinacion, limites de contexto o idioma porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yanfei0725/SNOR-Native-GPU-Optimizer
- Documentacion de formulas citada en el README: `docs/BLAPO_FORMULAS.md` (no se proporciona URL absoluta)
- Documentacion del Incremental Norm Engine citada en el README: `docs/INCREMENTAL_NORM_ENGINE.md` (no se proporciona URL absoluta)
- Figuras de resultados citadas en el README: `figures/fig1_step_time.svg`, `figures/fig2_loss_trajectory.svg`, `figures/fig3_coldstart_and_memory.svg`, `figures/fig4_small_workload.svg`, `figures/fig5_kernel_profile.svg`, `figures/fig6_ine_step_time.svg`, `figures/fig7_ursa_three_arms.svg`, `figures/fig8_fullwidth_ine_regression_gate.svg`, `figures/fig9_v6_features.svg`, `figures/fig10_wan22_5b_teacher.svg` (no se proporcionan URL absolutas)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
