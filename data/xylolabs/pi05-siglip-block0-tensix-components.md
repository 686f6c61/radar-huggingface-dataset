# Xylolabs/pi05-SigLIP-Block0-Tensix-Components

## Resumen

`Xylolabs/pi05-SigLIP-Block0-Tensix-Components` es un repositorio de componentes de pesos derivado de `lerobot/pi05_base`, publicado por Xylolabs y preparado para su uso en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Concretamente, contiene los pesos en FP32 del primer bloque del codificador de visión SigLIP del modelo pi0.5, una política robotica de visión-lenguaje-accion (VLA) pensada para control de robots manipuladores.

El repositorio no es un modelo ejecutable por si mismo: es un paquete de pesos parciales (`siglip-block0-fp32/`, unos 0.06 GB) orientado a integrarse en el stack nativo TT-NN y en el runbook del Model Zoo de Xylolabs. Su interes radica en que forma parte de la cadena de cuantizacion de pi0.5 para silicio Tenstorrent, un objetivo habitual de portabilidad de modelos robotica en hardware no-CUDA.

La relevancia actual de esta ficha reside en que documenta la precision y los pesos que acompañan a la evaluacion cerrada sobre LIBERO del modelo cuantizado (BFP de bloque-16), donde el autor reporta tasas de exito combinadas del 95.3% en BF16 y del 92.7% en configuraciones `bfloat4_b` con GPTQ. Es un componente de infraestructura, no un modelo generalista de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de vision SigLIP (transformer, hidden 1152, 16 cabezas, MLP 4304, GELU tanh, LayerNorm eps 1e-6, QKV fusionado en orden Q-K-V) |
| Parametros totales | 0.06 GB en FP32 para el bloque incluido; no disponible el recuento exacto de parametros del bloque |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica a este repositorio: pesos expuestos en FP32 sin cuantizar; el stack Tenstorrent soporta BF16, `bfloat8_b` (RTN y GPTQ) y `bfloat4_b` (RTN y GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy; backbone heredado Apache 2.0; licencia de codigo propia del loader |
| Formato de pesos | safetensors en FP32, empaquetados en la carpeta `siglip-block0-fp32/` con un script `load_components.py` |

## Arquitectura y entrenamiento

El repositorio extrae unicamente el primer bloque de atencion del codificador SigLIP utilizado en pi0.5. La geometria declarada es la del bloque estandar de SigLIP: dimension oculta de 1152, 16 cabezas de atencion, MLP de 4304, activacion GELU tanh, LayerNorm con epsilon 1e-6 y proyecciones QKV fusionadas en orden Q-K-V. Los tensores se sirven en FP32 e incluyen el script `load_components.py`, que expone la funcion `iter_component(folder, "vision_first_block")` para enumerar los tensores con sus formas y dtypes.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO para este bloque concreto: los pesos son una reinterpretacion de los pesos originales de `lerobot/pi05_base`, no un reentrenamiento. La innovacion tecnica que documenta el autor es la conversacion de los pesos al formato de bloque-16 BFP usado por TT-NN en silicio Tensix, junto con una evaluacion cerrada de la politica completa bajo cuantizacion post-entrenamiento (RTN y GPTQ). La evaluacion se realizo sobre `lerobot/pi05_libero_finetuned_v044` (commit `7152f13e34c6`, 3.35B parametros totales, 452 lineas transformer cuantizadas), con 50 episodios MuJoCo emparejados por suite y 150 por brazo experimental.

## Capacidades

- Extraccion y carga de pesos del primer bloque de vision SigLIP de pi0.5 en formato FP32 listo para TT-NN.
- Integracion con el stack `tenstorrent/tt-metal` para aceleradores Wormhole y Blackhole.
- Soporte de cuantizacion post-entrenamiento del modelo completo en BF16, `bfloat8_b` y `bfloat4_b`, tanto round-to-nearest (RTN) como GPTQ.
- Evaluacion de politica robotica de vision-lenguaje-accion en tareas LIBERO (suiten espacial, de objetivo y LIBERO-10).
- Capacidad de carga programatica mediante script Python (`load_components.py`) con enumeracion de tensores por nombre.
- Compatibilidad con el flujo de descarga `hf download` incluyendo un filtro de patron de fichero por carpeta.
- No dispone de generacion de texto libre, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un componente de pesos, no un modelo conversacional.

## Casos de uso

- Despliegue de pi0.5 en aceleradores Tenstorrent: el repositorio aporta los pesos del primer bloque SigLIP ya validados para el layout de Tensix, de modo que un equipo con Wormhole o Blackhole puede integrar el codificador de vision sin recuantizar desde cero.
- Evaluacion comparativa de precisión en robotica: sirve como base para reproducir las tablas BFP del autor y medir el impacto de `bfloat8_b` y `bfloat4_b` sobre la tasa de exito en LIBERO.
- Integracion en pipelines de inferencia TT-NN: el loader `load_components.py` permite cargar los tensores por nombre en scripts de inference y comprobar formas y dtypes antes de la ejecucion.
- Validacion de portabilidad de modelos VLA: util para equipos que migran politicas de `lerobot` desde CUDA a hardware propio y necesitan un punto de control intermedio por bloque.
- Pruebas de regresion numerica: al exponerse los tensores en FP32, permite comparar las salidas del bloque frente a la implementacion de referencia de SigLIP y detectar divergencias de layout o precision.
- Base para empaquetados derivados: otros repositorios de componentes pueden construir sobre esta carpeta `siglip-block0-fp32/` para generar variantes cuantizadas o fusionadas del mismo bloque.
- Documentacion de referencia para agentes de codigo: el flujo de descarga y carga via `hf download` mas script Python esta pensado para ser ejecutado por agentes automaticos en entornos de pruebas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluacion cerrada de la politica pi0.5 cuantizada sobre LIBERO (`lerobot/pi05_libero_finetuned_v044`, 3.35B, 452 lineas transformer cuantizadas), con 50 episodios MuJoCo por suite y 150 por configuración, en la rejilla BFP de bloque-16 de TT-NN.

| Precision | Spatial (50) | Goal (50) | LIBERO-10 (50) | Combined (150) | OL Cos | OL nRMSE | EEF drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 94.0% | 96.0% | 96.0% | 143/150 (95.3%) | 1.0000 | 0.000 | 0.00 cm |
| `bfloat8_b` (RTN) | 96.0% | 94.0% | 94.0% | 142/150 (94.7%) | 0.9996 | 0.027 | 1.21 cm |
| `bfloat4_b` (GPTQ) | 94.0% | 92.0% | 92.0% | 139/150 (92.7%) | 0.9975 | 0.071 | 1.68 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 96.0% | 96.0% | 86.0% | 139/150 (92.7%) | 0.9979 | 0.067 | 2.91 cm |
| `bfloat4_b` (RTN) | 94.0% | 84.0% | 84.0% | 131/150 (87.3%) | 0.9956 | 0.095 | 3.15 cm |

No se han publicado resultados de benchmarks del bloque SigLIP aislado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el componente cargado ocupa unos 0.06 GB en FP32, pero el modelo completo pi0.5 cuenta con 3.35B parametros, lo que condiciona el despliegue real.
- GPU recomendadas: no aplica para este repositorio, cuyo objetivo son aceleradores Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU de consumo: el bloque SigLIP en FP32 cabe holgadamente en cualquier GPU de consumo moderna; el modelo completo pi0.5 no se ha documentado para ese escenario en la informacion disponible.
- Opciones de despliegue: TT-NN y `tenstorrent/tt-metal`; el runbook del Model Zoo de Xylolabs documenta el procedimiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica metrica de rendimiento publicada son las tasas de exito y las metricas de deriva EEF de la evaluacion LIBERO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/pi05-SigLIP-Block0-Tensix-Components` | Bloque SigLIP de 0.06 GB en FP32; modelo base de 3.35B | No disponible | No evaluado de forma aislada | Gemma + Apache 2.0 heredada | Hugging Face, 63 descargas |
| `lerobot/pi05_base` | Modelo base completo | No disponible | No disponible en esta informacion | No disponible en esta informacion | Hugging Face, upstream del componente |
| `lerobot/pi05_libero_finetuned_v044` | 3.35B (452 lineas transformer cuantizadas) | No disponible | 143/150 en BF16 segun el autor | No disponible en esta informacion | Hugging Face, commit `7152f13e34c6` |
| `google/paligemma-3b-pt-224` | 3B | No disponible | No aplica (no es politica robotica) | No disponible en esta informacion | Hugging Face, backbone citado |

## Limitaciones y advertencias

- El repositorio contiene unicamente el primer bloque SigLIP: no es un modelo autonomo y no puede ejecutar inferencia de extremo a extremo sin el resto de los pesos de pi0.5.
- Los pesos estan pensados para el layout y la geometria de TT-NN en Tensix; usarlos fuera de ese stack exige reimplementar la carga y verificar formas y dtypes.
- Idioma limitado a ingles en la model card; no se documenta cobertura multilingue.
- Licencia Gemma: se heredan los Gemma Terms of Use y la Prohibited Use Policy, con restricciones de uso comercial e implementacion de la politica de uso prohibido que deben revisarse antes de produccion.
- El backbone hereda terminos Apache 2.0 y el cargador usa una licencia propia de codigo (`CODE_LICENSE`), lo que introduce varias capas de licenciamiento simultaneas.
- Los resultados LIBERO proceden de 50 episodios por suite (150 por configuracion); diferencias de 1-2 puntos entre configuraciones quedan dentro del ruido estadistico razonable y no deben interpretarse como mejoras robustas.
- No hay datos publicados sobre latencia, throughput, sesgos ni tasas de alucinacion; en el modelo completo pi0.5 aplicarian las limitaciones conocidas de las politicas VLA, no evaluadas en esta informacion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas del fabricante.
- No se proporcional informacion sobre seguridad fisica del robot ni sobre protocolos de parada de emergencia que deban acompañar al despliegue de la politica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tensix-Components
- Modelo base pi05: https://huggingface.co/lerobot/pi05_base
- Modelo afinado evaluado: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Backbone SigLIP citado: https://huggingface.co/google/paligemma-3b-pt-224
- Paper: https://huggingface.co/papers/2504.16054 (arXiv:2504.16054)
- Runbook del Model Zoo: https://modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/
- Repositorio de Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio de cuantizacion BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: `BENCHMARKS.md` en el propio espacio de Hugging Face
