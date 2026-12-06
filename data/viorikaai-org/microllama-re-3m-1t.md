# ViorikaAI-org/microllama-re-3m-1t

## Resumen

microllama-re-3m-1t es un checkpoint de ajuste supervisado (SFT) de un solo turno construido sobre el modelo base `ViorikaAI-org/microllama-re-3m-base`, desarrollado por ViorikaAI-org. Se trata de un modelo de lenguaje extremadamente pequeno, con 3.148.224 parametros totales, entrenado desde cero (from-scratch) sobre el dataset sintetico de cuentos infantiles TinyStories. El modelo base fue preentrenado con aproximadamente 63 millones de tokens y este checkpoint anade una fase de SFT sobre pares sinteticos usuario-asistente generados con un modelo local qwen3.5-0.8b.

El modelo resuelve un problema fundamentalmente educativo y de investigacion: explorar el comportamiento de un transformer tipo Llama a una escala minima, donde el entrenamiento completo es reproducible y el coste computacional es practicamente nulo. No esta pensado para uso en produccion ni para tareas reales, sino como banco de pruebas de pipelines de preentrenamiento, tokenizacion, enmascaramiento de perdida y ajuste supervisado.

Su relevancia actual es limitada y de nicho: sirve para estudiar como un modelo diminuto aprende (o falla en aprender) a mantener conversaciones de un solo turno, y para comparar el efecto del SFT sobre un preentrenamiento muy corto. El formato de prompt es `<|u|>{user}<|a|>{assistant}<|end|>`, sin system prompt, y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (from-scratch) |
| Parametros totales | 3.148.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | ViorikaAI-org/microllama-re-3m-base |
| Tokens de preentrenamiento (base) | ~63 millones (TinyStories) |
| Fase de ajuste | SFT de un solo turno |
| Formato de prompt | `<|u|>{user}<|a|>{assistant}<|end|>` |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo Llama entrenado desde cero, con 3.148.224 parametros. El modelo base `microllama-re-3m-base` fue preentrenado con aproximadamente 63 millones de tokens sobre el dataset `roneneldan/TinyStories`, un corpus sintetico de cuentos infantiles en ingles con vocabulario y estructura gramatical simplificados. Este checkpoint anade una fase de SFT sobre pares sinteticos `user -> assistant` generados mediante un modelo local qwen3.5-0.8b, que actua como escritor de prompts y de respuestas. Los pares fueron filtrados para eliminar respuestas largas y rechazos, y se anadieron saludos.

El entrenamiento de SFT se realizo durante 2 epocas con `batch_size=32`, optimizador AdamW (`lr=4e-4`, `weight_decay=0.05`) y scheduler coseno. La perdida se enmascara con `-100` en los tokens correspondientes a `<|u|>...<|a|>`, de modo que solo se optimiza la generacion de la respuesta del asistente. La perdida registrada paso de 3.720 en el paso 50 a 2.687 en el paso 250. No se documentan innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal ni arquitecturas hibridas; el interes reside precisamente en su simplicidad y escala minima.

## Capacidades

- Generacion de texto muy basica en ingles, limitada a respuestas cortas de un solo turno.
- Conversacion de un unico turno: responde a un mensaje del usuario sin mantener historial.
- Saludos y respuestas sociales simples (por ejemplo, "Hey" produce "Hello! What's your name?").
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue practicamente nula: solo ingles, y con vocabulario restringido por el tokenizador ajustado en TinyStories.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- No maneja prompts de eleccion forzada del tipo "A o B?" de forma fiable.

## Casos de uso

- Docencia y divulgacion sobre entrenamiento de LLM: permite ejecutar de principio a fin un pipeline de preentrenamiento y SFT en una sola GPU o incluso en CPU, mostrando el efecto del enmascaramiento de perdida y del scheduler coseno en un modelo de 3 millones de parametros.
- Pruebas de infraestructura de inferencia: sirve como modelo de humo para validar integraciones con `transformers`, pipelines de generacion y formatos de prompt antes de desplegar modelos mayores.
- Investigacion sobre tokenizadores: al estar el tokenizador ajustado en TinyStories, permite estudiar como un vocabulario limitado fragmenta terminos tecnicos y de jerga, y como eso afecta a la generacion.
- Experimentos de alineacion a escala minima: util para comparar tecnicas de SFT, filtrado de datos sinteticos y enmascaramiento de perdida en un entorno reproducible y de coste nulo.
- Generacion de respuestas cortas de caracter ludico o demostrativo: puede producir saludos y frases breves en ingles para prototipos de interfaz o ejemplos de documentacion.
- Analisis de fallos y alucinacion controlada: su tendencia a responder "Yes," como apertura segura y a fallar en elecciones forzadas lo convierte en un caso de estudio util para ensenar patrones de error en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de entrenamiento del SFT: 3.720 en el paso 50 y 2.687 en el paso 250.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), dado que el modelo tiene 3,1 millones de parametros; en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en Raspberry Pi o entornos CPU-only.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (metodo documentado en la model card); llama.cpp, Ollama o vLLM no estan documentados para este modelo y requeririan conversion previa.
- Latencia y throughput estimados: no disponibles; por el tamano, la generacion de 64 tokens deberia ser del orden de milisegundos en GPU y de decimas de segundo en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microllama-re-3m-1t | 3.148.224 | no disponible | en | MIT | Hugging Face |
| Modelos tipo TinyLlama / SmolLM (referencia de categoria) | cientos de millones a miles de millones | no disponible en esta ficha | multi | variable | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. La diferencia principal frente a modelos de la misma categoria (pequenos LLM de proposito general) es la escala, dos o tres ordenes de magnitud inferior, y el hecho de estar entrenado desde cero sobre TinyStories en lugar de sobre corpus web a gran escala.

## Limitaciones y advertencias

- Solo admite un turno: pasar historial de conversacion degrada la salida, segun la propia model card.
- Sobreutiliza "Yes," como apertura segura, lo que produce respuestas repetitivas y poco informativas.
- Falla en prompts de eleccion forzada del tipo "A o B?"; por ejemplo, ante "Tea or coffee?" responde con una frase incoherente.
- El tokenizador fue ajustado en TinyStories, por lo que la jerga y los terminos tecnicos se fragmentan mas de lo necesario.
- Riesgo elevado de alucinacion y de respuestas sin sentido, dado el escaso preentrenamiento (unos 63 millones de tokens).
- Capacidad multilingue practicamente inexistente: solo ingles y con vocabulario limitado.
- No apto para produccion, atencion al cliente, generacion de codigo ni tareas que requieran fiabilidad.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no ofrece garantias de calidad ni de seguridad.
- Los datos de SFT son sinteticos y generados por un modelo local, lo que puede introducir sesgos y artefactos del generador.

## Enlaces

- Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-3m-1t
- Modelo base: https://huggingface.co/ViorikaAI-org/microllama-re-3m-base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
