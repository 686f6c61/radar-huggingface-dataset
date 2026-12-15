# SZLHOLDINGS/szl-nedo

## Resumen

SZLHOLDINGS/szl-nedo no es un modelo de lenguaje, sino un repositorio espejo (mirror) alojado en Hugging Face del proyecto de GitHub szl-holdings/szl-nedo, una lane de trabajo centrada en la reproduccion gobernada del Neural Deformable Optimizer (NeDO). El proyecto upstream original es zhojyu/nedo, distribuido bajo licencia Apache-2.0 y asociado al paper disponible en zhoujingyu.com/nedo.pdf. La model card indica explicitamente que se trata de un espejo de codigo y documentacion y que no contiene pesos de modelo.

El objetivo declarado de la lane es reproducir NeDO sobre hardware Blackwell (RTX PRO 6000 de 98 GB), reconstruir el bucle de entrenamiento a partir del paper y su apendice, generar recibos de simulacion por ejecucion y extender el trabajo a dominios como ecuaciones de Burgers y solvers de PDE. El estado clinico del proyecto figura como UNKNOWN en la documentacion disponible.

Por su naturaleza, esta ficha no puede presentar especificaciones de un modelo de IA al uso (parametros, contexto, cuantizacion), ya que el repositorio no publica pesos ni arquitectura de un LLM. Los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de codigo y documentacion, no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (la model card indica explicitamente que no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de modelo de lenguaje. Segun la model card, la lane cubre la reproduccion gobernada de NeDO sobre una GPU Blackwell (RTX PRO 6000 de 98 GB) mediante especificaciones de job DSSE de szl-gpu-bridge, la reconstruccion del bucle de entrenamiento a partir del paper y su apendice, y la generacion de recibos de simulacion por cada ejecucion. El upstream zhojyu/nedo publica una implementacion simplificada solo de inferencia; el codigo de entrenamiento no esta liberado.

Las salvaguardas descritas (fail-closed) fijan la numerica al regimen del paper con acumulacion bf16/fp32 y sin rutas FP8, exigen recibos por ejecucion con hardware, versiones de CUDA/Warp y configuracion numerica, y requieren una comprobacion de paridad de residuos frente a las curvas publicadas en el paper para declarar PASS; una desviacion de paridad implica un STOP registrado. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Reproduccion gobernada de NeDO sobre hardware Blackwell con recibos de simulacion por ejecucion.
- Reconstruccion del bucle de entrenamiento a partir del paper y su apendice.
- Generacion de recibos de simulacion con curva de residuos y raiz de Merkle, conteo y magnitud de truncamiento DAT, hashes sha256 de pesos y escena, monotonicidad energetica y ABSTAIN ante umbral de tasa de truncamiento.
- Extensiones del estate segun el plan LAP104N (puerta inicial de Burgers, ruta PDE y servicio de solver cosmos condicionado a que la reproduccion sea PASS).
- No se describen capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni multilingues, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Reproduccion cientifica de NeDO: la lane ejecuta la reproduccion gobernada del optimizador sobre la GPU Blackwell y compara las curvas de residuos con las publicadas en el paper para declarar PASS o STOP.
- Auditoria de ejecuciones de entrenamiento: cada ejecucion genera un recibo con hardware, versiones de CUDA/Warp y configuracion numerica, lo que permite trazar y verificar experimentos de forma reproducible.
- Reconstruccion de codigo de entrenamiento: a partir del paper y su apendice se reconstruye el bucle de entrenamiento que el upstream no libera, util para equipos que necesitan reentrenar o adaptar NeDO.
- Validacion numerica estricta: las salvaguardas fijan bf16/fp32 sin FP8 y exigen paridad de residuos, adecuado para entornos donde la reproducibilidad numerica es requisito.
- Extension a problemas de PDE: la puerta de Burgers y la ruta PDE permiten aplicar el marco a ecuaciones diferenciales parciales una vez superada la reproduccion.
- Servicio de solver cosmos: condicionado a un PASS de reproduccion, la lane contempla desplegar un servicio de solver cosmos como extension del estate.
- Gestion de disciplina de recursos: FIRE_LOCK, VRAM y disciplina de tenant permiten que la GPU Blackwell aloje tenants mientras la cadena dojo gestiona las ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo declarada: Blackwell RTX PRO 6000 de 98 GB, sobre la que se ejecuta la reproduccion gobernada.
- Numerica fijada a bf16/fp32 con acumulacion; sin rutas FP8.
- No se dispone de estimaciones de VRAM para inferencia ni de modelos de cuantizacion, al no haber pesos publicados.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput estimados.

## Comparativa con modelos similares

No disponible. El repositorio es un espejo de codigo y documentacion de una lane de reproduccion de un optimizador, no un modelo de IA comparable con LLM u otros modelos de la misma categoria.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el repositorio no contiene pesos de modelo; es un espejo de codigo y documentacion.
- El espejo en Hugging Face es una instantanea tomada el 2026-12-14 y puede estar desactualizado respecto al repositorio de GitHub, que es la fuente de verdad.
- El proyecto upstream zhojyu/nedo no publica codigo de entrenamiento, solo una implementacion simplificada de inferencia.
- El estado clinico figura como UNKNOWN; la documentacion no describe el proyecto como no clinico ni declara politica de datos de pacientes o PHI.
- No se declara PASS sin paridad de residuos frente a las curvas del paper; una desviacion implica STOP registrado.
- No se contempla servicio de solver cosmos antes de que la reproduccion sea PASS.
- Las salvaguardas prohiben relajar puertas y fijan la numerica a bf16/fp32, lo que restringe el uso de FP8.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; el credito upstream corresponde a zhojyu/nedo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-nedo
- Repositorio GitHub (espejo): https://github.com/szl-holdings/szl-nedo
- Commit del espejo: https://github.com/szl-holdings/szl-nedo/commit/fa04ef5ef61af52bae88a8b2d7d05b211a57bdde
- Upstream: https://github.com/zhojyu/nedo
- Paper: https://zhoujingyu.com/nedo.pdf
