# project-galaxies/Poton-v1-135M

## Resumen
Poton-v1-135M es un modelo de lenguaje pequeno (SLM) de tipo decoder-only con 136.179.456 parametros, desarrollado por Project Galaxies (iniciativa de investigacion independiente de MD Shakib Mojumder Shuvon). Se ha entrenado al 100 % desde inicializacion aleatoria, sin destilacion ni pesos preentrenados, sobre GPU NVIDIA Tesla T4 accesibles, con el objetivo de validar una pila completa de preentrenamiento y postentrenamiento de bajo presupuesto en hardware de gama modesta.

El modelo emplea una arquitectura transformer con Grouped-Query Attention (GQA) intercalada entre atencion local con ventana deslizante y atencion global, activacion SwiGLU, RoPE y una receta de optimizacion hibrida Muon + AdamW con planificacion Warmup-Stable-Decay (WSD). Se ha entrenado sobre FineWeb-Edu y ajustado con instrucciones de SmolTalk, lo que le da un perfil conversacional basico orientado a tareas cotidianas de baja complejidad: borradores rapidos, enrutamiento de intenciones, resumenes cortos y asistencia en el borde.

Su relevancia actual radica en que demuestra que es posible entrenar y desplegar un SLM funcional en un entorno de investigacion con recursos limitados, con un peso en FP16 de unos 272 MB y capacidad de ejecucion en CPU de consumo a 20-25 tokens por segundo. La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, atencion local (ventana deslizante) y global intercaladas, SwiGLU y RoPE |
| Parametros totales | 136.179.456 (136,18 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en SafeTensors; el autor menciona ejecucion en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (model.safetensors, ~272 MB) |

## Arquitectura y entrenamiento
Poton-v1-135M es un transformer decoder-only de 136,18 M de parametros disenado especificamente para hardware de baja VRAM. Combina Grouped-Query Attention (GQA) con atencion intercalada entre local (sliding-window attention) y global, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). El modelo se distribuye con codigo personalizado (custom_code), por lo que requiere `trust_remote_code=True` al cargarse con `transformers`.

El entrenamiento se realizo integramente desde inicializacion aleatoria, sin destilacion ni pesos heredados, sobre GPU NVIDIA Tesla T4. La receta de optimizacion es hibrida: Muon + AdamW, con planificacion Warmup-Stable-Decay (WSD) y una perdida auxiliar Z-loss. El preentrenamiento uso FineWeb-Edu y el ajuste de instrucciones (SFT) empleo SmolTalk. El autor no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades
- Generacion de texto en ingles con perfil conversacional tras el ajuste SFT sobre SmolTalk.
- Razonamiento basico y respuesta a preguntas de sentido comun de baja complejidad (evaluado en HellaSwag, PIQA, ARC-Easy, WinoGrande, BoolQ y LAMBADA).
- Modelado de lenguaje y continuacion de texto (evaluado con perplejidad en FineWeb-Edu).
- Ejecucion en el borde (edge AI) y en CPU de consumo, con un peso de ~272 MB en FP16.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue: solo ingles.

## Casos de uso
- Borradores rapidos y generacion de texto corto en aplicaciones de escritorio o moviles: el modelo cabe en ~272 MB en FP16 y corre a 20-25 tok/s en CPU de consumo, lo que permite integrarlo localmente sin GPU.
- Enrutamiento de intenciones en asistentes conversacionales: su ajuste SFT sobre SmolTalk lo hace adecuado para clasificar o redirigir consultas simples dentro de un pipeline mayor, dejando las tareas complejas a modelos de mayor tamano.
- Resumenes breves de textos cortos en entornos con restricciones de memoria o energia, donde desplegar un modelo grande no esta justificado.
- Investigacion y docencia en entrenamiento de SLM: al haberse entrenado desde cero en T4 con receta Muon + AdamW y WSD, sirve como referencia reproducible para estudiar optimizacion hibrida y planificacion de tasa de aprendizaje.
- Prototipado de pipelines de generacion de texto con `transformers` y SafeTensors, gracias a su integracion estandar con la libreria y su licencia Apache 2.0.
- Evaluacion comparativa de tecnicas de atencion (GQA con ventana deslizante intercalada) en modelos pequenos, como banco de pruebas para medir el impacto de estas decisiones arquitectonicas.
- Asistencia conversacional offline en dispositivos con poca memoria, como complemento a sistemas basados en reglas para tareas de baja complejidad.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (0-shot) | acc_norm | 30,34 |
| ARC-Easy (0-shot) | acc_norm | 41,41 |
| PIQA (0-shot) | acc_norm | 59,79 |
| WinoGrande (0-shot) | acc | 53,12 |
| LAMBADA OpenAI (0-shot) | acc | 24,14 |
| BoolQ (0-shot) | acc | 49,57 |
| FineWeb-Edu (held-out val, 49k tokens) | cross-entropy base | 2,7791 |
| FineWeb-Edu (held-out val, 49k tokens) | perplejidad base | 16,10 |
| SmolTalk (held-out val) | cross-entropy SFT | 1,4187 |
| SmolTalk (held-out val) | perplejidad SFT | 4,13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~272 MB en FP16 (peso del modelo); el autor no detalla requisitos para otras precisiones.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en NVIDIA Tesla T4; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: si, dado el tamano de ~272 MB en FP16; no se detallan modelos concretos.
- Ejecucion en CPU: si, el autor reporta ~20-25 tok/s en una CPU de consumo estandar.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~20-25 tok/s en CPU de consumo (dato del autor); no hay datos de latencia en GPU.

## Comparativa con modelos similares
No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia de categoria, Poton-v1-135M compite en el segmento de SLM de ~135 M de parametros (tipo SmolLM-135M), pero no se han facilitado metricas de esos modelos para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poton-v1-135M | 136,18 M | no disponible | Apache 2.0 | Hugging Face (project-galaxies) |
| Alternativas de ~135 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo entrenado desde cero con recursos limitados (T4) y un checkpoint v1 de horizonte corto; el propio autor lo describe como una base honesta previa a preentrenamientos mas largos.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas de razonamiento, codigo o matematicas, dado su tamano y sus resultados en benchmarks (HellaSwag 30,34; LAMBADA 24,14).
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Requiere `trust_remote_code=True` por el uso de codigo personalizado, lo que implica ejecutar codigo del repositorio del autor; conviene revisarlo antes de usarlo en produccion.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que dependan de ellas.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de calidad ni de seguridad para produccion.
- No se detalla la longitud de contexto soportada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/project-galaxies/Poton-v1-135M
- Organizacion Project Galaxies: https://huggingface.co/project-galaxies
- Space de demostracion interactiva: https://huggingface.co/spaces/project-galaxies/Poton-v1-Showcase
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste de instrucciones: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
