# Xylolabs/pi05-base-Tenstorrent-Tensix

## Resumen

`Xylolabs/pi05-base-Tenstorrent-Tensix` es un repositorio de componentes de pesos derivado de `lerobot/pi05_base` (el modelo pi0.5 de robotica de LeRobot/Physical Intelligence), preparado por Xylolabs para su uso en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo completo: contiene unicamente los pesos del primer bloque de vision SigLIP en precision FP32, con el layout reorganizado para la arquitectura de esos NPU.

El bloque incluido corresponde al backbone visual de PaliGemma (ancho oculto 1152, 16 cabezas de atencion, MLP de 4304, GELU con aproximacion tanh, LayerNorm con epsilon 1e-6 y QKV fusionado en orden Q-K-V). El resto de bloques de vision, el modelo de lenguaje y el modelo de acciones de pi0.5 no se distribuyen en este repositorio.

Su relevancia es de nicho: sirve como pieza de integracion para quien quiera portar el encoder visual de pi0.5 a hardware Tenstorrent, y como ejemplo de publicacion de componentes parciales con trazabilidad de licencia (Gemma Terms of Use heredadas del backbone PaliGemma). El repositorio ocupa 0,1 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque transformer de vision SigLIP (parte de PaliGemma) con QKV fusionado; no es un modelo completo |
| Parametros totales | No disponible (solo se publica el primer bloque de vision; ~0,06 GB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32; el repo referenciado por el autor se llama `tensix-bfp-gptq`, pero no se documenta cuantizacion en esta ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy (heredadas); terminos Apache 2.0 del backbone separados; `CODE_LICENSE` solo para el loader |
| Formato de pesos | safetensors (FP32), con script `load_components.py` para carga por streaming |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye pesos de `lerobot/pi05_base`, un modelo de robotica vision-lenguaje-accion construido sobre PaliGemma (SigLIP como encoder visual y Gemma como backbone de lenguaje). El bloque publicado es el primero del encoder SigLIP, con dimension oculta 1152, 16 cabezas de atencion, anchura de MLP 4304, activacion GELU con aproximacion tanh, LayerNorm con epsilon 1e-6 y proyeccion QKV fusionada en el orden Q, K, V. El layout se ha adaptado para los NPU Tensix (Wormhole, Blackhole) de Tenstorrent.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla el esquema de cuantizacion BFP/block-floating-point que sugiere el nombre del repositorio de origen (`tensix-bfp-gptq`); los tensores publicados estan en FP32.

## Capacidades

- No es un modelo generativo autonomo: solo contiene pesos de un bloque de vision, por lo que no genera texto, codigo ni acciones por si mismo.
- Extraccion de caracteristicas visuales dentro de un pipeline SigLIP/PaliGemma, siempre que se combine con el resto de bloques y con el modelo de lenguaje y de acciones de pi0.5.
- Carga por streaming de tensores individuales mediante `iter_component(folder, "vision_first_block")` en PyTorch y safetensors.
- Integracion en flujos de robotica que repliquen la arquitectura original de pi0.5 (requiere el resto de componentes, no incluidos).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, audio o vision completa: no disponible en este repositorio.

## Casos de uso

- Portado del encoder visual de pi0.5 a Tenstorrent Wormhole o Blackhole: el bloque FP32 con layout adaptado permite validar la primera capa de vision en el NPU antes de portar el resto de la red.
- Verificacion numerica de una implementacion SigLIP propia: comparar las salidas del bloque 0 contra estos pesos en FP32 sirve como test de referencia frente a errores de layout QKV o de epsilon en LayerNorm.
- Benchmark de kernels de atencion y MLP en Tensix: al ser un bloque aislado de 1152x4304, es una carga de prueba manejable para medir latencia y throughput de kernels GELU/LayerNorm/GEMM.
- Integracion en pipelines de robotica de investigacion que ya usen `lerobot/pi05_base`: sustituir el bloque 0 por esta version permite probar el modelo completo con pesos reorganizados para el acelerador.
- Auditoria de cumplimiento de licencias en cadenas de derivados: el repositorio incluye `GEMMA_TERMS.txt`, `GEMMA_PROHIBITED_USE_POLICY.txt` y `NOTICE` con el aviso obligatorio, util como plantilla para redistribuciones de componentes Gemma.
- Docencia y estudio de arquitecturas VLM: el bloque aislado con hiperparametros explicitos (16 cabezas, 4304 de MLP, QKV fusionado) sirve para ilustrar la estructura interna de SigLIP sin cargar un modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,06 GB en FP32 para el bloque 0 aislado; el modelo pi0.5 completo requiere bastante mas, pero no se dispone de cifras en la informacion proporcionada.
- GPU recomendadas: no aplica de forma especifica; el bloque cabe en cualquier GPU consumer (RTX 3060 o superior) y en CPU.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole), segun el autor.
- Cabe en GPU consumer: si, con margen amplio, al tratarse de un unico bloque de ~60 MB.
- Opciones de despliegue: carga directa con PyTorch y safetensors mediante `load_components.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un bloque aislado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/pi05-base-Tenstorrent-Tensix` | Bloque de vision SigLIP (componente) | ~0,06 GB en FP32 (solo bloque 0) | No disponible | Gemma Terms of Use | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | Modelo VLA completo de robotica | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| `google/paligemma-3b-pt-224` | VLM completo (SigLIP + Gemma) | ~3B | No disponible en la informacion | Gemma Terms of Use | Hugging Face |

La comparativa directa no es equivalente: el repositorio de Xylolabs es un subconjunto de pesos de pi0.5, mientras que pi0.5 y PaliGemma son modelos completos. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable de extremo a extremo: faltan los bloques de vision restantes, el modelo de lenguaje y el modelo de acciones. Sin ellos no se puede ejecutar pi0.5.
- Los pesos estan en FP32; no se documenta ninguna variante cuantizada en esta ficha.
- La licencia Gemma Terms of Use y su Prohibited Use Policy son vinculantes para uso y distribucion, e incluyen las restricciones de la seccion 3.2; el uso comercial esta sujeto a esas condiciones.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Solo se declara soporte de ingles (`en`).
- El repositorio se renombro el 2026-11-27 desde `pi05-SigLIP-Block0-Tenstorrent-Tensix-Components`; rutas antiguas pueden no funcionar.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de robustez, al no tratarse de un modelo generativo completo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia publica de validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix
- Modelo base pi0.5: https://huggingface.co/lerobot/pi05_base
- Paper de pi0.5: https://huggingface.co/papers/2504.16054
- Backbone PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Repositorio referenciado por el autor: https://github.com/XylolabsInc/tensix-bfp-gptq
