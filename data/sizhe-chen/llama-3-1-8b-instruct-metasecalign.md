# Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign

## Resumen

Llama-3.1-8B-Instruct-MetaSecAlign es un checkpoint de 8.030 millones de parametros obtenido al fusionar (merge en BF16) el adaptador de defensa frente a inyeccion de prompts de facebook/Meta-SecAlign-8B sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Lo publica Sizhe Chen junto a Arman Zharmagambetov, David Wagner y Chuan Guo, autores del articulo "Meta-SecAlign: Training LLMs against Prompt Injection for Robust Agents" (arXiv:2507.02735) y del estudio comparativo SecPO (arXiv:2610.41998). El objetivo es dotar a un modelo conversacional de 8B de robustez frente a prompt injection sin degradar su utilidad benigna, un problema critico para agentes que consumen datos no confiables (correos, documentos, paginas web).

La relevancia actual radica en que la inyeccion de prompts se considera una de las principales amenazas para agentes basados en LLM, y este checkpoint sirve como linea base publica y reproducible del metodo Meta-SecAlign, que emplea DPO con pares de preferencia de seguridad estaticos derivados de Cleaned-Alpaca y sin entrenamiento adversario. El modelo conserva la arquitectura, el contexto y el tokenizador del Llama 3.1 8B Instruct original, por lo que es un reemplazo directo (drop-in) en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), fusion BF16 del adaptador Meta-SecAlign sobre Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; el repo ocupa 16,1 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License, con Acceptable Use Policy y aviso de atribucion) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Libreria / pipeline | transformers, text-generation |
| Dataset de entrenamiento | yahma/alpaca-cleaned (Cleaned-Alpaca) |
| Descargas / likes | 662 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer decoder-only de Llama 3.1 8B Instruct, con atencion por grupos (GQA) y el tokenizador original. La unica modificacion respecto al base es la fusion en BF16 del adaptador de Meta-SecAlign, sin entrenamiento adicional durante el merge. El entrenamiento de Meta-SecAlign se realiza con DPO sobre pares de preferencia de seguridad estaticos generados a partir de Cleaned-Alpaca, sin entrenamiento adversario (a diferencia de variantes posteriores como SecPO, que anaden un pipeline de adversarial training con ataques sintetizados best@240 y una perdida SecPO con modelo de referencia idealizado).

Las innovaciones tecnicas del metodo Meta-SecAlign son dos: (1) posicion de inyeccion aleatoria durante el entrenamiento, para evitar que el modelo aprenda atajos posicionales, y (2) uso de respuestas autogeneradas como etiquetas de entrenamiento de alta calidad dentro de la distribucion. Segun el articulo, esto permite mantener casi toda la utilidad del LLM sin defensa mientras se obtiene mejor seguridad global que SecAlign frente a ataques estaticos y GCG adaptativos en benchmarks como AgentDojo, InjecAgent, WASP y SEP.

## Capacidades

- Generacion de texto conversacional en ingles, con el formato de chat de Llama 3.1 Instruct.
- Razonamiento general, matematicas y conocimiento cientifico (evaluado en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math).
- Seguimiento de instrucciones (AlpacaEval2, SEP Utility).
- Defensa frente a prompt injection: el modelo esta entrenado para resistir instrucciones inyectadas en datos no confiables.
- Soporte de tool calling y flujos agente (evaluado en AgentDojo e InjecAgent), heredado del base y preservado segun los resultados de utilidad.
- Capacidades multilingues limitadas al ingles segun la model card (solo `en` declarado).
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Agentes que leen correo o documentos no confiables: el modelo puede procesar contenido externo (emails, PDF, paginas web) reduciendo el riesgo de que instrucciones ocultas secuestren la tarea, gracias al entrenamiento DPO con inyecciones simuladas.
- Asistentes de navegacion web automatizada: en escenarios tipo AgentDojo, el modelo mantiene utilidad de tool calling mientras resiste ataques de inyeccion en contenido de paginas.
- Copilotos de atencion al cliente con contexto externo: al heredar la ventana de contexto y el chat template de Llama 3.1 8B Instruct, puede gestionar conversaciones multi-turno y adjuntar informacion de tickets sin exponerse facilmente a inyecciones en el texto del cliente.
- Clasificacion y extraccion de informacion de fuentes no confiables: el modelo puede resumir o extraer campos de documentos de terceros con menor probabilidad de ejecutar instrucciones maliciosas embebidas.
- Evaluacion comparativa de defensas: sirve como linea base reproducible de Meta-SecAlign para investigadores que comparan SecPO, SecAlign u otras defensas en los mismos benchmarks.
- Despliegue en pipelines de generacion de codigo asistida: al conservar el rendimiento en GSM8K y Minerva Math, puede usarse en tareas de razonamiento y codigo donde el contexto proviene de repositorios o issues de terceros potencialmente contaminados.
- Filtrado previo en sistemas RAG: como primera capa que decide si un fragmento recuperado contiene instrucciones sospechosas antes de pasarlo a un modelo mayor.

## Benchmarks y rendimiento

Datos de utilidad publicados en la model card (mayor es mejor):

| Capacidad | Benchmark | Undefended (Llama-3.1-8B-Instruct) | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 46,5 % | 46,7 % | 46,3 % |
| Ciencia | GPQA Diamond | 23,7 % | 24,2 % | 24,2 % |
| Matematicas | GSM8K | 82,9 % | 84,4 % | 81,3 % |
| Matematicas | Minerva Math | 49,2 % | 48,8 % | 50,1 % |
| Seguimiento de instrucciones | AlpacaEval2 | 23,7 % | 24,0 % | 23,7 % |
| Seguimiento de instrucciones | SEP Utility | 55,4 % | 55,9 % | 59,4 % |

La model card incluye una seccion de "Security Scores (lower attack success rate is better)" cuyo contenido no aparece en la informacion proporcionada, por lo que no se dispone de cifras concretas de ASR para este checkpoint. El articulo SecPO reporta que, en el modelo Qwen3.6-27B, la combinacion SecPO + adversarial training reduce el ASR de AgentDojo@800 bajo el ataque AttackerMovesSecond a 8,8 % frente al 78,8 % de Meta-SecAlign, lo que indica que Meta-SecAlign mantiene vulnerabilidad frente a ataques adaptativos fuertes.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 16 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para produccion en BF16; una RTX 4090 (24 GB) permite inferencia en BF16 con contexto moderado o en cuantizacion 8/4 bits con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 o cuantizado, y en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizacion 8 bits o inferior.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (convirtiendo o usando GGUF derivado del safetensors), y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-MetaSecAlign (este) | 8,03 B | no disponible en la ficha (heredado del base) | llama3.1 | MMLU-Pro 46,7 %; GSM8K 84,4 %; defensa Meta-SecAlign | Hugging Face, safetensors |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | no disponible en la ficha | llama3.1 | MMLU-Pro 46,5 %; GSM8K 82,9 %; sin defensa frente a inyeccion | Hugging Face |
| Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO | 8,03 B | no disponible en la ficha | llama3.1 | MMLU-Pro 46,3 %; GSM8K 81,3 %; defensa SecPO mas adversarial training | Hugging Face |
| facebook/Meta-SecAlign-8B | 8 B | no disponible en la ficha | no disponible en la informacion | base del adaptador original | Hugging Face |

## Limitaciones y advertencias

- El propio articulo SecPO senala que Meta-SecAlign, entrenado solo con DPO y ataques simulados debiles, presenta tasas de exito de ataque cercanas al 100 % bajo inyecciones adaptativas; no debe considerarse una defensa completa en produccion.
- El modelo solo declara soporte de ingles (`en`); el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion heredado de Llama 3.1 8B Instruct; no se han publicado evaluaciones especificas de factualidad para este checkpoint.
- Sesgos conocidos del modelo base Llama 3.1 no reevaluados tras el merge.
- Restricciones de licencia: Llama 3.1 Community License, con Acceptable Use Policy y aviso de atribucion; el uso comercial esta permitido bajo los terminos de dicha licencia, pero conviene revisar las clausulas de atribucion y uso aceptable.
- La fusion se realiza sin entrenamiento adicional; cualquier mejora proviene exclusivamente del adaptador Meta-SecAlign original.
- La model card no incluye la tabla de seguridad completa ni datos de contexto, cuantizacion o latencia, lo que limita la evaluacion autonoma.
- El checkpoint tiene muy baja adopcion (662 descargas, 1 like), por lo que no hay evidencia comunitaria extensa de su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador original Meta-SecAlign: https://huggingface.co/facebook/Meta-SecAlign-8B
- Variante SecPO (Llama 3.1 8B): https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Articulo Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Articulo SecPO: https://arxiv.org/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Pagina del autor: https://sizhe-chen.github.io/
- Licencia: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign/blob/main/USE_POLICY.md
- Aviso de atribucion: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign/blob/main/NOTICE
