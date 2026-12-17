# prithivMLmods/molmoweb2_2B-GGUF

## Resumen

MolmoWeb2-2B es un agente web visual de 2.000 millones de parámetros desarrollado por el Allen Institute for AI (Ai2) junto con colaboradores académicos, publicado en diciembre de 2026 como el checkpoint final de reinforcement learning de la familia MolmoWeb2. Se obtiene mediante ajuste fino de Qwen/Qwen3.5-2B y está especializado en automatización de navegador: recibe una instrucción en lenguaje natural, una captura de pantalla actual de 1280×720 y las 30 acciones previas más recientes (hasta 16.384 tokens) para emitir una traza de razonamiento breve y una acción estructurada de navegador sobre una rejilla de coordenadas 0-1000.

La relevancia de esta ficha concreta reside en que se distribuye como GGUF cuantizado por prithivMLmods, con cuantizaciones desde BF16 (3,9 GB) hasta IQ2_XXS (848 MB), e incluye soporte de Multi-Token Prediction (MTP) para decodificación especulativa integrada en los propios pesos. Esto permite ejecutar un agente de navegador multimodal en GPUs de consumo de 8-16 GB mediante llama.cpp, sin necesidad de un modelo borrador separado.

El modelo base está disponible también en BF16 (4,4 GB) bajo licencia Apache 2.0, junto con variantes de 4B, 9B y 27B y checkpoints intermedios de las fases 1 y 2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabezas MTP para decodificación especulativa; base Qwen/Qwen3.5-2B |
| Parámetros totales | 1.942.653.248 (aproximadamente 2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (30 acciones previas más instrucción y captura) |
| Tipos de cuantización | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L y otras variantes del repo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en safetensors/BF16 |
| Pipeline | image-text-to-text |
| Tamaño del repo | 41,9 GB |
| Entrada visual | captura de pantalla única de 1280×720 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena en tres fases: dos etapas de ajuste fino supervisado sobre los datasets allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding (la etapa 2 incorpora trayectorias de rechazo de un paso con 4K ejemplos), seguidas de reinforcement learning online con GRPO sobre sitios web en vivo de WebGym (Microsoft). La salida combina una traza de razonamiento corta con una llamada de herramienta estructurada (`left_click`, `type`, `key`, `scroll`, `visit_url`, `history_back`, `wait`, `terminate`) expresada en coordenadas 0-1000.

La innovación técnica destacada en esta distribución GGUF es el repacking MTP: los ficheros incluyen cabezas adicionales de predicción multi-token dentro de la arquitectura principal, lo que permite decodificación especulativa sin un modelo borrador externo. Las cuantizaciones se han calibrado con importance matrix (imatrix) para preservar la calidad en bits bajos.

## Capacidades

- Generación de texto y razonamiento breve orientado a la toma de decisiones de agente.
- Comprensión de imágenes: interpretación de capturas de pantalla de navegador en resolución 1280×720.
- Tool calling / function calling estructurado con acciones de navegador predefinidas.
- Ejecución de agentes multi-paso con memoria de las 30 acciones previas.
- Grounding visual sobre rejilla de coordenadas 0-1000 para localizar elementos de la interfaz.
- Capacidad de rechazo: el modelo puede declinar ejecutar acciones no seguras o fuera de alcance (93,4% de tasa de rechazo en WebTailBench-Refusals).
- Soporte de decodificación especulativa mediante MTP integrado en los pesos GGUF.
- Multilingüe: no disponible; solo inglés.

## Casos de uso

- Automatización de tareas repetitivas en portales internos: el modelo recibe una instrucción como "descarga la factura del mes" y ejecuta clics, scroll y escritura sobre la interfaz, manteniendo el contexto de las 30 acciones previas para recuperarse de errores de navegación.
- Testing end-to-end de aplicaciones web: se integra en pipelines de CI/CD para recorrer flujos de usuario reales sobre entornos de staging, sustituyendo scripts frágiles basados en selectores CSS por un agente que interpreta la captura de pantalla.
- Asistentes de accesibilidad: un usuario con discapacidad motora dicta una tarea y el agente opera el navegador mediante las acciones estructuradas, con la traza de razonamiento como explicación auditable de cada paso.
- Extracción de datos de sitios sin API: el agente navega, localiza elementos mediante grounding visual y rellena formularios o copia valores, útil en tareas de investigación de mercado o monitorización de precios.
- Automatización de compras y reservas: con la tasa de rechazo del 93,4% en escenarios de refusals, el modelo puede operar tiendas online (evaluado en DeepShop con 40,9%) declinando acciones no autorizadas.
- Agentes de soporte para tareas administrativas en escritorio: combinado con un orquestador que le pasa capturas del navegador, gestiona flujos multi-paso como renovaciones de certificados o altas en servicios públicos.
- Evaluación de interfaces por parte de equipos de producto: el modelo recorre flujos de onboarding y registra dónde se bloquea o duda, sirviendo como heurística automatizada de usabilidad.

## Benchmarks y rendimiento

| Benchmark | MolmoWeb2-2B | Qwen3.5-2B (base) |
|---|---|---|
| WebVoyager | 68,4% | 29,7% |
| Online-Mind2Web (juez GPT-6 Luna) | 45,1% | 10,3% |
| DeepShop | 40,9% | no disponible |
| WebTailBench2 (proceso) | 30,7% | no disponible |
| WebTailBench2 (resultado) | 16,8% | no disponible |
| Odysseys (media por rúbrica) | 21,9% | no disponible |
| Odysseys (perfecto) | 6,5% | no disponible |
| WebTailBench-Refusals (tasa de rechazo) | 93,4% | no disponible |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF concretas en la información disponible; los datos anteriores corresponden al checkpoint BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 GB (IQ2_XXS, 848 MB de pesos) y 4-5 GB (BF16, 3,9 GB de pesos) más el overhead de la imagen de 1280×720 y la caché KV para 16.384 tokens.
- GPU recomendadas: el modelo base está pensado para ejecutarse en una única GPU de 8-16 GB mediante vLLM, SGLang o Transformers; en formato GGUF funciona en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, así como en Apple Silicon con Metal.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más usando cuantizaciones IQ4_XS o IQ4_NL (1,24-1,28 GB); las cuantizaciones de 2 y 3 bits permiten incluso GPUs de 4-6 GB, con pérdida de calidad.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM, SGLang y Transformers; el repo está marcado como endpoints_compatible y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada; el soporte MTP está diseñado para acelerar la inferencia local mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-2B (esta ficha) | ~2B | 16.384 tokens | Agente web visual | Apache 2.0 | GGUF + BF16 en HF |
| MolmoWeb2-4B / 9B / 27B | 4B / 9B / 27B | no disponible | Agente web visual (misma familia) | Apache 2.0 | checkpoints en HF |
| Qwen3.5-2B (base) | ~2B | no disponible | LLM multimodal generalista | no disponible en esta ficha | HF |
| Agentes web basados en modelos de 7B+ | 7B o superior | variable | Agente web visual | variable | variable |

La ventaja diferencial de MolmoWeb2-2B frente a su base Qwen3.5-2B es el salto en WebVoyager (68,4% frente a 29,7%) y Online-Mind2Web (45,1% frente a 10,3%), a costa de especializarse en tareas de navegador y perder generalidad. Frente a sus hermanos 4B/9B/27B, la variante 2B es la única que cabe con holgura en GPUs de 8 GB en cuantización de 4 bits.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse sobre sitios web en vivo de WebGym puede heredar sesgos de los sitios visitados.
- Riesgo de alucinación: el modelo emite trazas de razonamiento y coordenadas; en cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS) la pérdida de calidad puede degradar el grounding visual y provocar clics en coordenadas erróneas.
- Limitaciones de contexto e idioma: solo inglés; ventana de 16.384 tokens que cubre 30 acciones previas, por lo que tareas muy largas requieren resumen o truncado del historial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B y de los datasets MolmoWebMix2.
- Caveat para producción: las evaluaciones se han realizado con un juez externo (GPT-6 Luna) y sobre sitios en vivo, lo que introduce variabilidad; los resultados de las cuantizaciones GGUF no están medidos y pueden diferir del BF16.
- Entrada visual única: no procesa vídeo ni múltiples capturas simultáneas; la resolución está fijada a 1280×720.
- Requiere un orquestador externo que capture pantallas, ejecute las acciones y gestione el bucle del agente; el modelo por sí solo no controla el navegador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Dataset principal: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Modelo base de partida: https://huggingface.co/Qwen/Qwen3.5-2B
