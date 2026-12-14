# StargateAfrica/Madiba1-0.8B

## Resumen

Madiba1-0.8B es un modelo de generacion de texto conversacional desarrollado por StargateAfrica. Se trata de un modelo pequeno, con aproximadamente 752 millones de parametros, construido sobre la arquitectura `qwen3_5_text`, lo que lo situa en la familia de transformadores densos derivados de Qwen 3.5. Su proposito principal es ofrecer generacion de texto y conversacion en lenguas africanas, con soporte declarado para afrikaans, ingles y un conjunto amplio de idiomas del sur de Africa (ndebele del sur, sesotho, sesotho del sur, setsuana, suazi, tsonga, venda, xhosa y zulu).

El modelo resulta relevante por su enfoque en un nicho poco cubierto por los grandes laboratorios: la cobertura linguistica de idiomas africanos de bajos recursos, empaquetada en un tamano lo bastante reducido como para ejecutarse en hardware de consumo. La disponibilidad de pesos en safetensors y GGUF facilita su despliegue tanto en pipelines de servidor como en entornos locales mediante llama.cpp u Ollama.

No obstante, conviene senalar que el acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo, y la licencia es una licencia de investigacion academica propia de StargateAfrica, lo que condiciona su uso comercial. La informacion publica disponible es limitada y muchos detalles tecnicos no estan documentados en los metadatos consultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer denso, familia Qwen 3.5) |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (niveles concretos no disponibles); safetensors en precision original |
| Idiomas soportados | af, en, nr, nso, ss, st, tn, ts, ve, xh, zu (segun tags; metadatos de idioma no disponibles) |
| Licencia | stargate-africa-research-academic-licence (acceso restringido) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura identificada en los metadatos como `qwen3_5_text`, es decir, un transformador denso de la familia Qwen 3.5 adaptado a generacion de texto. Con 752 millones de parametros, se trata de un modelo compacto orientado a eficiencia en inferencia mas que a maximizar capacidad bruta. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste supervisado conversacional.

Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento extendido) en la informacion disponible. El pipeline declarado es `text-generation` con tags `conversational`, lo que sugiere un ajuste orientado a dialogo, pero los detalles del proceso de alineacion no estan publicados.

## Capacidades

- Generacion de texto conversacional multi-turno en los idiomas africanos declarados y en ingles.
- Cobertura multilingue de once idiomas del sur de Africa, incluyendo xhosa, zulu, sesotho, setsuana, tsonga, venda, suazi y ndebele del sur.
- Generacion de texto general y respuesta a instrucciones (pipeline text-generation).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en Hugging Face Inference Endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en lenguas africanas: el modelo puede gestionar conversaciones en xhosa, zulu o sesotho para empresas que operan en Sudafrica y paises vecinos, reduciendo la dependencia de modelos grandes y costosos para idiomas de bajos recursos.
- Traduccion asistida y localizacion: util como motor de borrador para traducir contenido entre ingles y los idiomas del sur de Africa, con revision humana posterior dado el tamano del modelo.
- Asistentes conversacionales en dispositivos: con ~0,75B de parametros y pesos GGUF, puede ejecutarse en portatiles o incluso en moviles de gama alta mediante llama.cpp u Ollama, habilitando asistentes offline.
- Generacion de contenido educativo: produccion de material de lectura, resumenes y ejercicios en idiomas africanos para plataformas educativas que carecen de contenido nativo.
- Prototipado rapido de aplicaciones NLP: su tamano reducido permite iterar rapidamente en investigacion academica sobre procesamiento de lenguas africanas sin necesidad de clústeres de GPU.
- Chatbots de servicio publico: administraciones y ONG pueden desplegar asistentes en idiomas locales para informacion ciudadana, con la ventaja de que el modelo cabe en una unica GPU de consumo.
- Investigacion linguistica: analisis de generacion y cobertura en idiomas de bajos recursos, comparando comportamiento entre las once lenguas declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en FP16 (0,75B x 2 bytes), alrededor de 0,8-1 GB en cuantizacion de 8 bits y 0,4-0,5 GB en cuantizacion de 4 bits (estimacion teorica; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. Para servidores, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU mediante GGUF.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors (compatibilidad no verificada); Hugging Face Inference Endpoints por el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia muy baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Madiba1-0.8B | ~0,75B | no disponible | 11 (africa austral + en) | research-academic (StargateAfrica) | Restringido |
| Qwen2.5-0.5B | 0,49B | 32K (tipico en la familia) | multilingue amplio | Apache 2.0 | Abierto |
| Qwen3-0.6B | 0,6B | 32K (tipico en la familia) | multilingue amplio | Apache 2.0 | Abierto |
| Gemma 3 1B | 1B | 32K (tipico) | multilingue amplio | Gemma license | Abierto con condiciones |

La comparativa se basa en caracteristicas generales de la familia; no se dispone de datos de rendimiento de Madiba1-0.8B para contrastar. Su diferenciador principal es la cobertura especifica de idiomas africanos y su licencia academica restrictiva, frente a las licencias permisivas de las alternativas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion a pipelines automatizados.
- Licencia de investigacion academica: el uso comercial esta sujeto a la licencia `stargate-africa-research-academic-licence`; es imprescindible revisar los terminos antes de cualquier despliegue productivo.
- Riesgo de alucinacion: con ~0,75B de parametros, la fiabilidad factua es limitada; no se recomienda para tareas que exijan precision sin verificacion.
- Cobertura desigual entre idiomas: al tratarse de un modelo pequeno entrenado para once lenguas, es probable que el rendimiento varie notablemente entre ellas; no hay evaluaciones publicadas.
- Longitud de contexto desconocida: no se documenta la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones multilingues, lo que impide comparar objetivamente con alternativas.
- Sesgos: no documentados; los modelos entrenados en corpus limitados de idiomas de bajos recursos tienden a reflejar sesgos de las fuentes disponibles.
- Madurez: con 8 descargas y 2 likes en el momento de la consulta, el ecosistema y la validacion comunitaria son practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Madiba1-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
