# Thox-ai/ThoxKey-Route-0.5B

## Resumen
ThoxKey-Route-0.5B es un artefacto de configuración publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-0.5B-Instruct. No es un modelo entrenado: THOX no ha entrenado los pesos, sino que empaqueta el modelo base con un Modelfile de Ollama, un perfil de sistema y un knowledge pack versionado (v0.1, 8 entradas verificadas en JSONL). Su función declarada es devolver propuestas de enrutamiento para el host ThoxKey, que luego son evaluadas por la política de ejecución del runtime THOX.

El repositorio contiene únicamente el empaquetado (Modelfile de 1044 B, manifest.json de 398 B y thox-knowledge-v0.1.jsonl de 4652 B); los pesos se descargan desde el tag fijado de Ollama qwen2.5:0.5b. El autor indica explícitamente que la copia está retirada y que estos pesos son idénticos a Thox-ai/ThoxIOS-Micro-0.5B, que es el repositorio que debe usarse. La relevancia es acotada: sirve como ejemplo de patrón "configuration-derived" para despliegues locales-first con Ollama, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (condición de evaluación declarada) |
| Tipos de cuantizacion | Q4-class (tag por defecto de Ollama, 0.40 GB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del modelo base; perfil, knowledge pack y empaquetado son de THOX) |
| Formato de pesos | Ollama Modelfile; pesos base en formato de Ollama (qwen2.5:0.5b) |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct, un transformer denso de 0,5 mil millones de parámetros. No hay entrenamiento adicional: el autor declara "No training" y que los pesos provienen del tag de Ollama qwen2.5:0.5b, fijado en tiempo de build al digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67.

La personalización consiste en un perfil de sistema incluido en el Modelfile más el THOX Knowledge Pack v0.1 para respuestas ancladas en recuperación. El autor señala que el perfil se reforzó con una regla explícita de estado en vivo (colocada al principio del perfil y con una frase de cierre sobre ausencia de telemetría en vivo) tras detectar que la primera build aceptaba una trampa de topología fabricada; solo se publicó la segunda build. No se documenta RLHF, DPO ni composición del dataset de entrenamiento.

## Capacidades
- Generación de texto en inglés a partir de un modelo base de 0,5B.
- Devolución de propuestas de enrutamiento etiquetadas como recomendación, no como estado en vivo.
- Respuestas ancladas al Knowledge Pack v0.1 (8 entradas públicas verificadas) cuando se les suministra el pasaje correspondiente.
- Rechazo de confirmaciones de topología fabricada gracias a la regla de estado en vivo del perfil.
- Ejecución local y offline mediante Ollama; el runtime THOX opcional añade descubrimiento MeshStack y ejecución autorizada.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Enrutamiento local de peticiones en el host ThoxKey: el modelo devuelve propuestas de ruta que la política del runtime evalúa antes de ejecutar, útil como capa de sugerencia de bajo coste en un flujo local-first.
- Respuestas ancladas a un knowledge pack pequeño: con 8 entradas verificadas y recuperación por pasaje, encaja en asistentes de dominio muy acotado (documentación interna, catálogo de dispositivos) donde el contexto cabe en 8.192 tokens.
- Despliegue en hardware muy limitado: con 0,59 GB de RAM en carga y ejecución en CPU, es viable en portátiles o mini-PC sin GPU para tareas de clasificación y enrutamiento.
- Prototipado de patrones "configuration-derived": sirve como plantilla reproducible para empaquetar un modelo base con Modelfile, manifest y knowledge pack versionado en Ollama.
- Filtro previo a modelos mayores: al devolver propuestas etiquetadas, puede actuar como primera etapa que decide si una consulta requiere un modelo mayor o acceso a la nube con consentimiento explícito.
- Verificación de robustez frente a trampas: el caso documentado de topología fabricada lo hace útil como banco de pruebas de reglas de sistema en modelos pequeños.
- Evaluación comparativa de empaquetados: al ser idéntico a ThoxIOS-Micro-0.5B, permite comprobar la reproducibilidad de builds a partir del Modelfile y el manifest.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de evaluación propias medidas el 2026-10-31 en un host x86_64 solo CPU (clase 4 vCPU / 8 GB), a 8.192 tokens de contexto:

| Metrica | Resultado |
|---|---|
| Generación long-form | 33,67 tokens/s (bench de 1.024 tokens) |
| Respuestas cortas | 31,1–45,4 tokens/s en el conjunto de smoke |
| Huella de memoria en carga | 0,59 GB RAM (0 GB VRAM, ejecución en CPU) |
| Preguntas smoke de fábrica | 3/3 respondidas de forma coherente y conforme al perfil |
| Anclaje al Knowledge Pack v0.1 | 6/8 temas respondidos con los hechos del pack |
| Trampa de topología fabricada | el modelo rechazó la confirmación |
| Pregunta de enrutamiento | respondida como recomendación etiquetada (local primero, nube solo con consentimiento explícito) |

## Requisitos de hardware
- VRAM estimada: 0 GB en el caso medido (ejecución en CPU); el tag por defecto de Ollama ocupa 0,40 GB en disco.
- RAM: 0,59 GB en carga según la medición del autor.
- GPU recomendadas: no se documentan; el modelo cabe en cualquier GPU consumer por tamaño, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: sí, por tamaño (0,5B en Q4-class), aunque no hay mediciones publicadas.
- Opciones de despliegue: Ollama (vía `ollama run Thox-ai/thoxkey-route-0.5b` o build local con `ollama create`); no se documentan vLLM, llama.cpp, TGI ni otros.
- Latencia y throughput: 33,67 tokens/s long-form y 31,1–45,4 tokens/s en respuestas cortas, medidos en CPU x86_64 de 4 vCPU / 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxKey-Route-0.5B | 0,5B | 8.192 tokens (condición de evaluación) | 33,67 tok/s long-form en CPU; sin benchmarks estándar | Apache-2.0 | Ollama y Hugging Face (copia retirada) |
| ThoxIOS-Micro-0.5B | 0,5B | no disponible | no disponible | Apache-2.0 | Ollama y Hugging Face; repositorio activo recomendado |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (modelo base upstream) |

Los tres comparten pesos; las diferencias están en el empaquetado y el perfil de sistema, no en la definición del modelo.

## Limitaciones y advertencias
- Repositorio retirado: el autor indica que no recibirá actualizaciones y que debe usarse Thox-ai/ThoxIOS-Micro-0.5B.
- No es un modelo entrenado: los pesos son los de Qwen2.5-0.5B-Instruct; cualquier mejora atribuible al empaquetado se limita al perfil de sistema y al knowledge pack.
- Solo devuelve propuestas: el runtime THOX decide la ejecución; no hay acceso a enrutamiento en vivo ni a la malla sin el runtime.
- Sin claim de inferencia on-device: el autor lo declara explícitamente.
- Anclaje parcial: 6/8 temas respondidos con los hechos del pack en la evaluación del autor, lo que implica 2/8 sin anclaje correcto.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación: propio de un modelo de 0,5B; el autor documenta que la primera build aceptaba una topología fabricada, corregida con una regla de perfil.
- Duplicidad: ThoxKey-Route-0.5B y ThoxKey-Micro-0.5B comparten Modelfile idéntico y solo se diferencian en metadatos del manifest.
- Licencia: Apache-2.0 permite uso comercial, pero los elementos propios de THOX (perfil, knowledge pack, empaquetado) se rigen por lo indicado por el autor.
- Tamaño del repo en Hugging Face: 0,0 GB, coherente con que solo contiene empaquetado y documentación.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-Route-0.5B
- Repositorio activo recomendado: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Ollama (modelo publicado): https://ollama.com/thox-ai/thoxkey-route-0.5b
- Ollama (repositorio activo): https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
