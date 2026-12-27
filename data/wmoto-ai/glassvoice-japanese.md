# wmoto-ai/glassvoice-japanese

## Resumen
Glassvoice Japanese v14 es una extensión no oficial en japonés del sintetizador biomecánico de tracto vocal 3D Glassvoice, desarrollada por wmoto-ai. No se trata de un modelo TTS neuronal convencional: un controlador motor de 3,22 millones de parámetros predice controles musculares laríngeos y articulatorios a 100 Hz, y el audio se genera mediante la simulación física de un tracto vocal a 48 kHz implementada en WebAssembly (`live-sim.wasm`), sin vocoder neuronal.

El paquete incluye además un modelo auxiliar de duración de fonemas (273.921 parámetros) y variantes cuantizadas en int8 para su carga en el runtime WASM upstream (`chimera-nn.wasm`). Está entrenado con 4,52 horas de Mozilla Common Voice 22.0 en japonés, usando una inventario de 44 fonemas de OpenJTalk y alineamiento forzado con MMS_FA.

Su relevancia es experimental: demuestra que se puede hacer síntesis de voz articulatoria completamente ejecutable en navegador con pesos de pocos megabytes. Las métricas de inteligibilidad son bajas (STOI 0,573, eSTOI 0,377 en 24 enunciados), por lo que el autor lo posiciona explícitamente como demo de investigación y no como TTS de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador motor MLP (172 → 256 → 66 a 100 Hz) + modelo de duración MLP (72 → 128 → 1) sobre simulador físico de tracto vocal 3D a 48 kHz |
| Parametros totales | 3.222.082 (motor) + 273.921 (duración) = 3.496.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo por enunciado) |
| Tipos de cuantizacion | FP32 (PyTorch `state_dict`) e int8 (formato CHNN, kind=1 y kind=2) |
| Idiomas soportados | Japonés (`ja`) con rasgos de acento tonal de Tokio |
| Licencia | MIT (incluye avisos de copyright upstream de Chimera y Glassvoice) |
| Formato de pesos | PyTorch `state_dict` (.pt), CHNN int8 (.bin), JSON de métricas |

## Arquitectura y entrenamiento
El modelo no sintetiza audio directamente. Un motor de red neuronal tipo MLP de tres capas (172 entradas, 256 ocultas, 66 salidas) predice a 100 Hz los controles musculares de laringe y tracto articulatorio que alimentan el simulador biomecánico 3D de Glassvoice. Un segundo MLP (72 → 128 → 1) predice la duración de cada fonema. Los objetivos motores provienen del FastInverseConformer de Glassvoice (MIT), según la model card.

El entrenamiento usa Mozilla Common Voice 22.0 en japonés (CC0-1.0): 5.081 enunciados (2.067 femeninos, 3.014 masculinos), 4,52 horas, divididos en 5.017 de entrenamiento y 64 de desarrollo reservado. El frontend emplea un inventario de 44 fonemas de OpenJTalk (`pyopenjtalk`, BSD-3-Clause) con características de acento tonal de Tokio, y el alineamiento se hizo con `torchaudio` MMS_FA. Los presets de hablante (`sakura`, `haruka`, `kenji`, `takumi`) corresponden a medianas de tamaños de pliegue vocal y tracto por sexo, no a hablantes individuales. No se menciona RLHF ni DPO, algo esperable al no ser un modelo de lenguaje.

## Capacidades
- Síntesis de voz en japonés mediante control muscular articulatorio, no mediante vocoder neuronal.
- Generación de audio a 48 kHz a partir de la simulación física del tracto vocal.
- Control de duración de fonemas mediante modelo dedicado.
- Predicción de parámetros articulatorios (mandíbula, apertura labial, soporte, F0, posición lingual) a 100 Hz.
- Inferencia en WebAssembly, ejecutable en navegador.
- Cuantización int8 con paridad casi exacta frente a FP32 (r = 0,999995).
- No soporta tool calling, function calling, agentes ni generación de texto.
- No dispone de capacidades multimodales más allá de la salida de audio.

## Casos de uso
- Demo interactiva en navegador: el modelo y el simulador WASM permiten ejecutar síntesis de voz japonesa en cliente sin servidor ni GPU, como en la demo pública.
- Investigación en síntesis articulatoria: útil para estudiar el mapeo entre fonemas y controles musculares en un entorno físico interpretable.
- Educación en fisiología vocal: los parámetros motores a 100 Hz permiten visualizar movimientos articulatorios (mandíbula, labios, lengua) junto con el audio.
- Prototipado de interfaces avanzadas de bajo peso: su tamaño (menos de 4 millones de parámetros totales) habilita integraciones embebidas donde no cabe un TTS neuronal.
- Experimentos de personalización vocal: los presets medianos por sexo sirven como punto de partida para explorar variaciones de tracto y pliegue vocal.
- Validación de cuantización int8 en WASM: sirve como referencia para evaluar la pérdida de fidelidad al paso a CHNN int8.

## Benchmarks y rendimiento
Evaluación sobre 64 enunciados de desarrollo no vistos:

| Metrica | Resultado |
|---|---|
| Paridad int8 WASM vs FP32 | r = 0,999995 |
| Correlación motor (mandíbula) | 0,81 |
| Correlación motor (LipGap) | 0,76 |
| Correlación motor (Support) | 0,71 |
| Correlación motor (CT / F0) | 0,70 |
| Correlación motor (TongueY) | 0,68 |
| MAE de duración | 19,48 ms (r = 0,51) |
| STOI (24 enunciados) | 0,573 |
| eSTOI (24 enunciados) | 0,377 |

No hay resultados de benchmarks como MMLU, HumanEval o GSM8K porque no aplican a esta categoría. La métrica de inteligibilidad es baja según el propio autor.

## Requisitos de hardware
- VRAM/hardware: los pesos FP32 ocupan del orden de 14 MB (3,5 M parámetros × 4 bytes); la versión int8 ronda los 3,5 MB. No requiere GPU dedicada.
- Ejecución en CPU: viable en cualquier CPU moderna e incluso en navegador vía WASM.
- GPU: no se han documentado requisitos de GPU específicos ni pruebas en A100, H100 o RTX 4090; no son necesarias.
- Despliegue: runtime WASM upstream (`chimera-nn.wasm` + `live-sim.wasm`); los checkpoints PyTorch se cargan con `torch.load(..., weights_only=True)` para uso en scripts.
- Latencia y throughput: no disponibles en la información proporcionada.
- Cabe en hardware de consumo y dispositivos móviles con soporte WebAssembly, así como en edge computing de recursos mínimos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glassvoice Japanese v14 | ~3,5 M | no aplica | STOI 0,573 / eSTOI 0,377 | MIT | Hugging Face, WASM en navegador |
| Glassvoice upstream (Chimera) | no disponible | no aplica | no disponible | MIT | GitHub |
| TTS neuronales japoneses (p. ej. VITS) | no disponible en la información | no aplica | no disponible | variable | ecosistema TTS |

No se dispone de datos comparables de modelos de la misma categoría en la información proporcionada; la única referencia directa es el proyecto Glassvoice y su inspiración Chimera, que comparten la misma arquitectura biomecánica.

## Limitaciones y advertencias
- Inteligibilidad limitada: STOI 0,573 y eSTOI 0,377 en evaluación, lo que el autor reconoce explícitamente; no debe usarse en producción como TTS.
- Es un proyecto no oficial, sin afiliación con los autores upstream de Glassvoice o Chimera.
- Dataset pequeño (4,52 horas) y solo japonés; no hay soporte para otros idiomas.
- Los presets de hablante son medianas por sexo, no voces individuales; podría haber sesgos de representación.
- No hay información sobre RLHF, filtrado de datos o evaluación de sesgos.
- Riesgo de artefactos y errores en fonemas concretos; el MAE de duración (19,48 ms) indica imprecisión temporal.
- El tamaño del repositorio es 0,0 GB y la publicación es muy reciente (27-12-2026) con 0 descargas y 0 likes, por lo que no ha sido validada por la comunidad.
- Licencia MIT; no se identifican restricciones comerciales explícitas, pero conviene revisar los avisos de copyright upstream incluidos en `LICENSE`.

## Enlaces
- Hugging Face: https://huggingface.co/wmoto-ai/glassvoice-japanese
- Repositorio upstream Glassvoice: https://github.com/nicholaslocascio/glassvoice
- Proyecto inspirador Chimera: https://github.com/jamesondh/chimera-vocal-synth
- Demo pública: https://glassvoice-ja.namabeer.workers.dev
