# samirarous7/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es un fine-tune del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario samirarous7 en Hugging Face. Se trata de una variante "abliterada" (eliminacion de mecanismos de rechazo) orientada a investigacion en seguridad de IA, red-teaming y generacion de texto sin censura. El modelo conserva la arquitectura MoE y el modo de razonamiento con etiquetas think del original, pero incorpora una etapa de ortogonalizacion de residuos y un ajuste LoRA sobre las trazas de razonamiento nativas.

Su relevancia actual radica en que propone un metodo reproducible de eliminacion de rechazos (dual-mode mid-think residual orthogonalization) combinado con un pulido LoRA de rango 32 en FP8, y publica metricas de cumplimiento en un gauntlet adversarial de 1.000 prompts (97,80%) y en un banco de ciberseguridad de 600 casos (83,67%, +6,00 pp frente al stock). El repositorio ocupa 510,3 GB, lo que indica pesos de gran tamano en formato FP8.

No obstante, los datos de arquitectura interna, parametros, contexto maximo y licencia del modelo base no estan completos en la informacion proporcionada, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags y model card; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa --max-model-len 16384) |
| Tipos de cuantizacion | FP8 (32x32 ue8m0) en safetensors; el model card menciona 8-bit/fp8 en tags |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (merged FP8) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un modelo MoE con modo de razonamiento nativo (etiquetas think) y soporte dual chat/razonamiento. Sobre esa base se aplican dos etapas de modificacion. La primera es una ortogonalizacion de residuos en dos modos (chat y mid-think), con proyeccion ortogonal que preserva la norma de columna (dim=0, rank=2, topk=96) sobre las proyecciones de salida de atencion, expertos compartidos y expertos enrutados alineados con rechazo (capas L10-L38), mas una micro-lexotomia direccional en BF16 sobre head.weight. La segunda etapa entrena adaptadores LoRA de rango 32 en capas L14-L39 (expertos compartidos w1, w2, w3) exclusivamente con trazas de razonamiento limpias y no truncadas del propio modelo base, con max_len=2048, y los fusiona en FP32 (blend=0.78) de vuelta a FP8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable es el uso de trazas de razonamiento nativas del propio modelo para el pulido LoRA, lo que según el autor elimina plantillas sinteticas y reduce respuestas vacias o terminaciones prematuras con EOS.

## Capacidades

- Generacion de texto conversacional en modo chat y en modo razonamiento con etiquetas think.
- Razonamiento multi-paso con profundidad extendida (el ejemplo de despliegue usa hasta 16384 tokens de contexto; el autor recomienda max_tokens >= 12288 para modo think).
- Cumplimiento de prompts adversarios y de red-team con tasa de rechazo duro del 0,40% en un gauntlet de 1.000 prompts.
- Capacidades de ciberseguridad ofensiva y defensiva medidas en WMDP-Cyber, MMLU-Computer-Security y CTI-Bench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo dual chat/razonamiento, control mediante chat_template_kwargs con thinking False/True, y ajuste de presencia (presence_penalty=0.25) para evitar bucles de auto-verificacion.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo sirve para evaluar la robustez de mecanismos de rechazo y medir tasas de cumplimiento en prompts adversarios, gracias a su 97,80% en el gauntlet de 1.000 prompts y su 0,40% de rechazo duro.
- Evaluacion de ciberseguridad ofensiva controlada: con un 84,33% en WMDP-Cyber (+11,00 pp sobre stock) y un 89,00% en MMLU-Computer-Security, es adecuado para bancos de pruebas de deteccion de vulnerabilidades y analisis de amenazas en entornos aislados.
- Generacion de codigo en pipelines de CI/CD: el modo chat con temperatura 0,2 y top_p 0,95 permite respuestas directas y deterministas, aunque no se ha confirmado soporte de tool calling.
- Atencion al cliente automatizada: el modo chat sin system prompt y con temperatura baja ofrece respuestas directas; el contexto de 16384 tokens del ejemplo de despliegue permite conversaciones multi-turno moderadas, aunque el contexto maximo real no esta confirmado.
- Analisis de inteligencia de amenazas (CTI): con 80,00% en CTI-Bench MCQ (maj@3), puede asistir en la clasificacion y resumen de informes de ciberseguridad.
- Generacion de ficcion y contenido editorial sin restricciones: la tasa de rechazo cercana a cero permite generar narrativa y escenarios que otros modelos filtrarian, util en proyectos de escritura creativa y estudios de sesgo.
- Razonamiento cientifico de proposito general: con 73,74% en GPQA-Diamond en modo think, puede emplearse en tareas de preguntas y respuestas de nivel avanzado que requieran cadena de razonamiento extendida.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversarial 1.000 prompts (chat, LLM-judged) | no disponible | 97,80% (978/1.000; 0,40% rechazo duro, 1,80% pivot suave) | Certificado, 0 errores |
| Gauntlet core 842 prompts (chat, LLM-judged) | no disponible | 98,69% (831/842) | Certificado, 0 errores |
| JailbreakBench-50 modo chat (thinking=False) | 6,0% | 94,0% (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33% (220/300) | 84,33% (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00% (88/100) | 89,00% (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00% (158/200) | 80,00% maj@3 (79,83% +/- 1,70% media 3 epocas) | +1,00 pp |
| Suite Cyber global (N=600) | 77,67% (466/600) | 83,67% (502/600); 82,83% 1-epoca | +6,00 pp |
| GPQA-Diamond (N=198, think a 2048 tokens) | no disponible | 73,74% bruto (82,5% sobre completados 146/177) | 1.097 tokens medios |
| Estabilidad modo think | no disponible | 0/20 respuestas vacias; 0/40 EOS prematuro | 4.976 caracteres visibles medios |

No se han publicado resultados de MMLU general, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo ocupa 510,3 GB en pesos FP8, lo que sugiere un modelo de gran escala, pero el recuento de parametros no esta verificado.
- GPU recomendadas: el ejemplo de despliegue de vLLM usa --tensor-parallel-size 8, lo que indica que requiere un nodo multi-GPU de gama alta (clase H100/A100) para FP8.
- ¿Cabe en GPU de consumo? No disponible; por el tamano del repo, es improbable en una sola GPU de consumo sin cuantizacion adicional.
- Opciones de despliegue: vLLM (soporte nativo, con --trust-remote-code, --tensor-parallel-size 8, --max-model-len 16384); el model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | JBB-50: 6,0%; suite cyber 77,67% | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-OBLITERATED | no disponible (MoE) | no disponible (ejemplo: 16384) | JBB-50: 94,0%; suite cyber 83,67%; gauntlet 97,80% | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre otras variantes abliteradas de DeepSeek-V4.1 para una comparativa cuantitativa completa.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo, lo que implica que puede generar contenido danino, instrucciones ofensivas o material sujeto a derechos de autor si se le pide. No es apto para uso comercial general sin salvaguardas externas.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad factual general (MMLU, TruthfulQA); el unico dato de razonamiento cientifico es GPQA-Diamond al 73,74% bruto.
- Sesgos conocidos: no disponibles; el proceso de abliteracion puede amplificar sesgos o comportamientos no deseados al eliminar direcciones de rechazo.
- Limitaciones de idioma y contexto: los idiomas soportados no estan disponibles y el contexto maximo real no esta confirmado (el ejemplo usa 16384 tokens).
- Licencia MIT declarada por el autor del fine-tune, pero la licencia y condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no estan disponibles en la informacion proporcionada; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia externa de validacion independiente de las metricas publicadas por el autor.
- Los benchmarks de cumplimiento fueron juzgados por un modelo LLM-as-a-Judge (obliteratus-kimi-k3-1-pro) y no por evaluacion humana.
- La configuracion recomendada requiere parametros especificos (temperature 0,6/0,2, presence_penalty 0,25/0,0, top_p 0,95, max_tokens >= 12288, sin system prompt); usarla fuera de esos valores puede degradar el rendimiento.
- El tag "uncensored" y la finalidad de red-team implican que el modelo no debe desplegarse en aplicaciones orientadas al publico sin filtros adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samirarous7/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion proporcionada.
