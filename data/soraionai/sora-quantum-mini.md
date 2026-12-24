# SoraionAI/Sora-Quantum-Mini

## Resumen

Sora-Quantum-Mini es un modelo de lenguaje conversacional publicado por SoraionAI, distribuido en formato GGUF y derivado mediante ajuste fino (fine-tuning) de Qwen3-4B-Instruct-2507, bajo licencia Apache 2.0. Se presenta como un asistente de tipo mezcla de expertos (MoE) orientado a consultas de programación, finanzas y desarrollo profesional, con soporte para inglés e hindi (hinglish).

El modelo se comercializa como una alternativa ejecutable en local sin límites de API, compatible con llama.cpp, Ollama y LM Studio. Su relevancia radica en la combinación de una base abierta consolidada (Qwen3, 4 mil millones de parámetros) con un conjunto de datos de ajuste muy reducido (850 ejemplos de identidad y 2.000 ejemplos adicionales), lo que lo convierte en un caso de estudio de adaptación ligera y de despliegue en hardware de consumo.

No obstante, conviene señalar que, aunque el autor lo etiqueta como MoE, los metadatos del Hub indican 4.022.468.096 parámetros de pesos completos y el archivo GGUF corresponde a un Qwen3-4B denso: no hay evidencia en la información disponible de una arquitectura de mezcla de expertos real con parámetros activos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso heredado de Qwen3-4B-Instruct-2507 (el autor lo etiqueta como MoE, pero los metadatos indican 4.022.468.096 parámetros totales sin parámetros activos diferenciados) |
| Parametros totales | 4.022.468.096 (según metadatos del Hub) |
| Parametros activos | no disponible (no se confirma arquitectura MoE real) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3-4B-Instruct-2507.Q4_K_M.gguf`); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros con decodificación autoregresiva estándar. Sobre esa base se aplicó un ajuste fino supervisado con 850 ejemplos de identidad y 2.000 ejemplos adicionales orientados a programación, finanzas y carrera profesional, según declara el autor. No se especifica el uso de RLHF, DPO ni otras fases de alineación posteriores al ajuste supervisado.

La conversión a GGUF se realizó con las herramientas de Unsloth, y el repositorio incluye un Modelfile de Ollama para despliegue directo. La model card describe el modelo como una mezcla de expertos ("Many experts. One model."), pero esa afirmación no se sostiene con los metadatos publicados: el tamaño de pesos coincide con el de un Qwen3-4B denso y no se documenta ningún enrutador de expertos ni parámetros activos. La única innovación técnica documentada es, por tanto, el proceso de ajuste y cuantización, no una arquitectura nueva.

## Capacidades

- Generación de texto conversacional en inglés e hindi (hinglish).
- Orientación temática a programación, finanzas y desarrollo de carrera, según los datos de ajuste declarados.
- Ajuste de identidad y estilo mediante ejemplos específicos incluidos en el entrenamiento.
- Compatibilidad con el formato de chat Jinja (uso con `llama-cli --jinja`) y con Modelfile de Ollama.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades de visión, audio o modo thinking explícito: no disponible (no documentado).

## Casos de uso

- Asistente de programación local: el modelo puede resolver preguntas sobre código en inglés o hinglish desde una máquina personal, sin depender de API, usando la cuantización Q4_K_M incluida en el repositorio.
- Consultas financieras en hinglish: permite responder dudas básicas sobre productos financieros o terminología en el idioma del usuario gracias al ajuste específico en inglés e hindi.
- Orientación profesional y de carrera: su conjunto de datos de ajuste incluye ejemplos de carrera, lo que lo hace adecuado para conversaciones de consejo laboral en entornos con poca conectividad.
- Prototipado de chatbots multilingües en entornos de desarrollo: al estar disponible en GGUF y con Modelfile de Ollama, se integra rápidamente como backend de pruebas para aplicaciónes conversacionales en inglés e hindi.
- Despliegue en entornos de privacidad estricta: al ejecutarse localmente con llama.cpp u Ollama, se evita el envío de datos a servicios externos, útil para prototipos con datos sensibles.
- Evaluación y estudio de ajuste ligero: el modelo sirve como ejemplo reproducible de fine-tuning de Qwen3 con un conjunto de datos pequeño (2.850 ejemplos totales) y conversión a GGUF con Unsloth.
- Uso como base en CI/CD para pruebas de integración de pipelines de inferencia local: al ser pequeño (~4B) y estar cuantizado en Q4_K_M, permite validar configuraciones de llama.cpp u Ollama en máquinas estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, un modelo de 4.022 millones de parámetros ocupa aproximadamente 2,5 GB de pesos (el tamaño del repo es de 2,5 GB), más overhead de contexto y KV cache, lo que suele situar el consumo total en el rango de 3 a 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva para Q4_K_M; GPU de mayor memoria permiten cuantizaciones superiores o contextos mayores, aunque el repositorio solo distribuye Q4_K_M.
- Cabe en GPU de consumo: sí, en GPUs como RTX 3060, RTX 4060 o superiores con 6-8 GB de VRAM; también es viable en inferencia mixta CPU+GPU o solo CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf SoraionAI/Sora-Quantum-Mini --jinja`), Ollama (Modelfile incluido) y LM Studio; vLLM y TGI no están documentados para este repositorio GGUF.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sora-Quantum-Mini | 4.022 M | no disponible | en, hi | Apache 2.0 | GGUF (Q4_K_M) | Ajuste ligero de Qwen3-4B con 2.850 ejemplos |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en esta ficha | multilingüe | Apache 2.0 | safetensors / GGUF | Modelo original de Alibaba, base del fine-tuning |
| Modelos Qwen3 en GGUF de terceros | ~4.000 M | variable | multilingüe | Apache 2.0 | GGUF | Alternativas comunitarias de cuantización del mismo base |

La comparación cuantitativa con modelos de la misma categoría no está disponible en la información proporcionada. El único punto de comparación documentado es Qwen3-4B-Instruct-2507, la base sobre la que se aplica el ajuste fino.

## Limitaciones y advertencias

- Inconsistencia en la etiqueta MoE: la model card afirma "mixture of experts", pero los metadatos del Hub y el archivo GGUF corresponden a un Qwen3-4B denso; conviene no planificar despliegues asumiendo comportamiento MoE.
- Contexto no documentado: se desconoce la longitud máxima de contexto real del modelo y de su configuración GGUF.
- Cobertura idiomática limitada: solo inglés (en) e hindi (hi); no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación: es un ajuste ligero sobre 4B parámetros con solo 2.850 ejemplos; en tareas técnicas (finanzas, programación avanzada) puede generar información incorrecta con alta probabilidad.
- Sesgos: no se documentan análisis de sesgos ni evaluación de seguridad; el dataset de identidad puede inducir respuestas sesgadas hacia la marca del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y atribución tanto de SoraionAI como de Qwen3.
- Métricas ausentes: sin benchmarks ni mediciones de latencia/publicaciones, la calidad en producción no está validada de forma independiente.
- Poca tracción del repositorio: 0 descargas y 0 likes en el momento de creación de la ficha; el modelo es muy reciente (creado el 24 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Quantum-Mini
- Sitio web del autor: https://www.soraionai.in
- Modelo base: Qwen3-4B-Instruct-2507 (pendiente de enlace oficial en la información disponible)
