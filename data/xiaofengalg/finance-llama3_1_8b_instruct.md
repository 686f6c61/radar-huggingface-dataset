# XiaofengAlg/Finance-llama3_1_8B_instruct

## Resumen

Finance-llama3_1_8B_instruct es un ajuste fino (fine-tuning) supervisado del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, desarrollado por XiaofengAlg y publicado en Hugging Face en septiembre de 2024. El modelo está especializado en el dominio financiero y económico, y se ha entrenado sobre el dataset BAAI/IndustryInstruction_Finance-Economics, parte del conjunto IndustryInstruction de BAAI. El objetivo es ofrecer un asistente conversacional bilingüe (chino e inglés) capaz de responder con mayor precisión a preguntas de finanzas, economía y materias relacionadas que el modelo base genérico.

Arquitectura y tamaño: se trata de un transformer decoder-only de 8.030.261.248 parámetros (8B), heredado íntegramente de Llama 3.1 8B Instruct, con la misma ventana de contexto de 128.000 tokens y el mismo tokenizador. El ajuste se realizó con Llama-Factory, la herramienta de fine-tuning de código abierto, y el resultado se distribuye en formato safetensors con pesos en precisión original (el repositorio ocupa 16,1 GB).

Relevancia: el modelo es un ejemplo típico de adaptación de dominio sobre una base ya alineada por instrucciones. Resulta útil para quienes necesitan un asistente financiero ligero, desplegable en una sola GPU de 24 GB en cuantización de 8 bits, y que mantiene las capacidades conversacionales y de tool calling del Llama 3.1 original. Su accesibilidad está restringida (gated): es necesario aceptar las condiciones de la licencia Llama 3.1 en Hugging Face para descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino supervisado |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con GGUF/AWQ/GPTQ por ser Llama 3.1) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.1 8B Instruct: transformer decoder-only con 32 capas, atención con RoPE, GQA (grouped-query attention) y normalización RMSNorm. No se ha modificado la estructura; únicamente se han reentrenado los pesos mediante fine-tuning supervisado (SFT) con Llama-Factory. El dataset de entrenamiento es BAAI/IndustryInstruction_Finance-Economics, un conjunto de instrucciones del dominio financiero y económico elaborado por BAAI dentro de su colección IndustryInstruction. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al SFT.

La innovación técnica es limitada por diseño: se trata de una adaptación de dominio, no de una arquitectura nueva. Se heredan del modelo base las capacidades de atención de contexto largo (hasta 128K tokens), el soporte de tool calling y el modo conversacional multi-turno. El ajuste busca mejorar la terminología, el razonamiento numérico y el estilo de respuesta en el ámbito financiero sin degradar las capacidades generales del Llama 3.1 original.

## Capacidades

- Generación de texto y razonamiento en el dominio financiero y económico (análisis de estados financieros, explicación de conceptos económicos, resumen de informes).
- Conversación multi-turno con memoria de contexto larga (hasta 128.000 tokens).
- Razonamiento matemático y numérico básico aplicado a cálculos financieros.
- Soporte de tool calling / function calling heredado del modelo base.
- Capacidad de agentes y razonamiento multi-paso (multi-step reasoning) heredada de Llama 3.1 Instruct.
- Multilingüismo limitado a inglés y chino; no se garantiza un rendimiento equivalente en otros idiomas.
- No dispone de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente financiero conversacional: el modelo puede mantener diálogos multi-turno sobre productos financieros, presupuestos o conceptos económicos, aprovechando la ventana de 128K tokens para incorporar documentación extensa como contexto.
- Análisis de informes anuales: dado que acepta contextos largos, se puede introducir un informe financiero completo y solicitar resúmenes, extracción de métricas o comparativas entre ejercicios.
- Generación de respuestas para atención al cliente en banca: con tool calling puede consultar saldos o estados de cuenta mediante APIs, y redactar respuestas en inglés o chino según el usuario.
- Educación financiera: explicación de conceptos de economía y finanzas a distintos niveles de profundidad, con ejemplos y terminología adaptada.
- Extracción y estructuración de datos financieros: a partir de textos no estructurados (noticias, comunicados), el modelo puede generar tablas o JSON con cifras y entidades relevantes.
- Soporte a analistas en pipelines internos: integrado vía vLLM o TGI, puede servir como primer filtro para clasificar consultas financieras y derivar las complejas a modelos mayores.
- Prototipado de agentes de investigación económica: combinando tool calling con contextos largos, se pueden construir agentes que consulten fuentes y sinteticen información en varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16/BF16 (pesos de 8B), unos 9-10 GB en cuantización de 8 bits y unos 5-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegues de alta concurrencia; L40S o RTX A6000 para servidores de gama media.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en RTX 3090/4080 o superiores en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp, Ollama (previa conversión a GGUF) y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Finance-llama3_1_8B_instruct | 8B | 128K | Llama 3.1 Community | Gated en Hugging Face |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | Gated en Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128K | Apache 2.0 | Abierta |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | Apache 2.0 | Abierta |

El modelo se diferencia de Llama 3.1 8B Instruct únicamente por el ajuste de dominio financiero; en el resto de especificaciones es idéntico. Frente a Qwen2.5-7B-Instruct y Mistral-7B-Instruct-v0.3, ofrece menor libertad de licencia (Llama 3.1 Community frente a Apache 2.0) pero mayor contexto nativo que Mistral v0.3 y un enfoque específico en finanzas. No se dispone de datos de benchmarks que permitan comparar rendimiento real entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un dataset de instrucciones financieras, puede reproducir sesgos presentes en dicho corpus y en el modelo base; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: elevado en un dominio donde las cifras y afirmaciones deben ser verificadas; no debe usarse como fuente única para decisiones de inversión o cumplimiento normativo.
- Limitaciones de contexto e idioma: aunque soporta 128K tokens, el rendimiento puede degradarse en contextos muy largos; el multilingüismo se limita a inglés y chino.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso comercial (incluida la obligación de atribución y restricciones para empresas con más de 700 millones de usuarios mensuales); es necesario revisar los términos antes de un despliegue en producción.
- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face.
- Caveat de producción: no se han publicado evaluaciones formales de calidad ni benchmarks; se recomienda validar el modelo con un conjunto propio antes de integrarlo en flujos críticos.
- Madurez: con solo 2 descargas y 4 likes en el momento de la consulta, la comunidad de usuarios es muy reducida y el soporte es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/Finance-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/BAAI/IndustryInstruction_Finance-Economics
- Colección IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Herramienta de fine-tuning Llama-Factory: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
