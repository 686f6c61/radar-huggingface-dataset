# peachyogurt/kod-analiz-ft-v4-gguf

## Resumen

kod-analiz-ft-v4-gguf es un modelo de lenguaje afinado para auditoría de seguridad de código, desarrollado por el usuario de Hugging Face peachyogurt (equipo del proyecto académico de la Universidad de Gazi, asignaturas CENG367 y CENG472). Se construye sobre Qwen/Qwen2.5-7B-Instruct mediante un ajuste fino QLoRA con "experience replay" en dos etapas, y se distribuye en formato GGUF cuantizado Q4_K_M para su uso completamente offline con Ollama. El modelo está especializado en la detección y clasificación de vulnerabilidades según 23 clases de MITRE CWE y cubre 11 lenguajes de programación.

El paquete incluye además un modelo de embeddings multilingüe (Qwen3-Embedding-0.6B en GGUF Q8_0, 1024 dimensiones y 32K de contexto) que acompaña a un índice vectorial de 10.385 vectores para un pipeline RAG local. El objetivo declarado es permitir auditorías de seguridad de código en entornos air-gapped, sin conexión a internet.

Es relevante por su enfoque práctico: empaqueta un LLM de 7B especializado, un modelo de embeddings y los ficheros de configuración de Ollama en un único repositorio, de modo que un equipo puede montar un asistente de revisión de seguridad de código completamente local. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no publica resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct), ajuste fino QLoRA |
| Parámetros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el modelo afinado; el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens (dato del modelo base, no confirmado para el ajuste) |
| Tipos de cuantización | Q4_K_M (fichero principal, 4,36 GB); el modelo de embeddings incluido va en Q8_0 |
| Idiomas soportados | 11 lenguajes de programación (según la model card); idiomas naturales no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (kod-analiz-ft-v4_Q4_K_M.gguf y Qwen3-Embedding-0.6B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros, y se ajusta mediante QLoRA, es decir, adaptación de bajo rango sobre una cuantización del modelo base. La model card describe un entrenamiento con "experience replay" en dos etapas (two-stage experience-replay QLoRA), una técnica que reutiliza ejemplos previos durante el ajuste para mitigar el olvido catastrófico de las capacidades originales del modelo base. El ajuste se orienta a la clasificación de vulnerabilidades en 23 clases de MITRE CWE y se menciona un componente denominado "MITRE CWE Arbiter" entrenado junto al modelo.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se detalla la innovación técnica más allá del esquema de experience replay. El paquete incluye un segundo modelo, Qwen3-Embedding-0.6B, con 1024 dimensiones de embedding y 32K de contexto, pensado para indexar y recuperar fragmentos de código o documentación de vulnerabilidades en un pipeline RAG local.

## Capacidades

- Análisis de seguridad de código: detección y clasificación de vulnerabilidades en 23 clases MITRE CWE.
- Cobertura de 11 lenguajes de programación (no se detalla cuáles en la información disponible).
- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Integración en pipeline RAG: el modelo de embeddings Qwen3-Embedding-0.6B permite recuperar contexto de un índice local de 10.385 vectores.
- Funcionamiento completamente offline mediante Ollama, sin conexión a internet.
- Soporte multilingüe de embeddings (el modelo de embeddings es multilingüe según la model card).
- Tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen2.5 lo soporta, pero no se confirma para este ajuste).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Auditoría de seguridad en entornos air-gapped: el modelo se importa en Ollama con `ollama create` y permite revisar código sin conexión, adecuado para organizaciones que no pueden enviar código a servicios en la nube.
- Revisión de pull requests en CI/CD: integrado en un pipeline local, el modelo puede clasificar fragmentos de código contra las 23 clases CWE antes de fusionar cambios.
- Formación en codificación segura: dado su origen académico (CENG472 Secure Coding), sirve como herramienta docente para que estudiantes identifiquen vulnerabilidades en ejercicios.
- Asistente RAG de base de conocimiento de vulnerabilidades: combinado con el índice de 10.385 vectores y Qwen3-Embedding-0.6B, permite consultar documentación de CWE y recuperar ejemplos relevantes.
- Triaje de hallazgos de analizadores estáticos: el modelo puede priorizar y explicar alertas generadas por herramientas SAST, clasificándolas por tipo de CWE.
- Análisis de código legado multilingüe: al cubrir 11 lenguajes de programación, puede aplicarse a bases de código con mezcla de lenguajes en una misma organización.
- Generación de informes de seguridad: el modelo puede redactar explicaciones de vulnerabilidades detectadas y recomendaciones de remediación a partir del contexto recuperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 4,36 GB, por lo que se estima un uso de VRAM de aproximadamente 5-6 GB con overhead de contexto (estimación propia, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPU consumer con 8 GB o más de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 de 8 GB o superiores, aunque no está confirmado.
- Opciones de despliegue: Ollama (método documentado por el autor mediante Modelfile.ft y Modelfile.qwen3emb). Otros runners GGUF como llama.cpp serían compatibles por formato, pero no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| kod-analiz-ft-v4-gguf | 7B | no disponible (base: 128K) | Seguridad de código, 23 CWE | apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-7B-Instruct (base) | 7B | 128K | Propósito general | apache-2.0 | safetensors, GGUF |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K | Código | apache-2.0 | safetensors, GGUF |

La comparación con modelos especializados en seguridad de código de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de uso en producción ni validación independiente.
- No se publican benchmarks: no es posible verificar la precisión en la detección de CWE frente a alternativas.
- Origen académico: desarrollado como proyecto de asignatura, sin indicios de un proceso de evaluación formal o revisión por pares.
- Riesgo de alucinación: como todo LLM, puede generar clasificaciones CWE incorrectas o inventar explicaciones de vulnerabilidades; requiere validación humana.
- Contexto del ajuste no confirmado: la ventana de contexto efectiva tras el ajuste QLoRA no está documentada.
- Idiomas naturales no especificados: solo se indican 11 lenguajes de programación; no se detalla el soporte de idiomas humanos.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías; conviene revisar la licencia del modelo base Qwen2.5-7B-Instruct.
- Dependencia de Ollama: el flujo documentado asume Ollama; otros entornos requerirían adaptación manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peachyogurt/kod-analiz-ft-v4-gguf
- Repositorio GitHub del proyecto: https://github.com/KtoxTheNisa/script_proje
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo de embeddings: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
