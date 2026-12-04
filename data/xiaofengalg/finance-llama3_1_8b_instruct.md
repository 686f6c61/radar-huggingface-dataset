# XiaofengAlg/Finance-llama3_1_8B_instruct

## Resumen

Finance-llama3_1_8B_instruct es un ajuste fino (fine-tune) del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, desarrollado por XiaofengAlg y publicado en Hugging Face en septiembre de 2024. El modelo esta especializado en el dominio financiero y economico ("金融经济" en la nomenclatura original) y se ha entrenado sobre datasets de instrucciones por industria, concretamente BAAI/IndustryInstruction_Finance-Economics y BAAI/IndustryInstruction.

Tecnicamente hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.248 parametros totales (segun los pesos en safetensors), y anade un ajuste supervisado orientado a tareas de finanzas y economia en ingles y chino. Al estar construido sobre Llama 3.1, conserva la ventana de contexto de 128.000 tokens del modelo base, aunque la model card no documenta explicitamente si el ajuste preserva esa capacidad en la practica.

Su relevancia es limitada pero concreta: ofrece un punto de partida ya afinado para dominios financieros sin necesidad de entrenar desde cero, con la ventaja de partir de un modelo base ampliamente soportado por el ecosistema (vLLM, llama.cpp, TGI, Ollama). No obstante, el repositorio tiene 0 descargas y solo 4 likes en el momento de la consulta, y el acceso esta restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada explicitamente para el fine-tune) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estandar de Llama 3.1 (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en, zh |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer decoder-only de Llama 3.1 8B Instruct, que emplea atencion con RoPE, normalizacion RMSNorm y activacion SwiGLU, con 32 capas y un tamano de capa oculta de 4096. El ajuste se ha realizado sobre datasets de instrucciones por industria publicados por BAAI (IndustryInstruction_Finance-Economics e IndustryInstruction), lo que sugiere un entrenamiento supervisado (SFT) con pares instruccion-respuesta de tematica financiera y economica.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. Tampoco se documentan innovaciones tecnicas propias: el valor del modelo reside en la especializacion de dominio sobre una base ya instruida, no en cambios arquitectonicos.

## Capacidades

- Generacion de texto y razonamiento general heredados de Llama 3.1 8B Instruct.
- Especializacion en dominio financiero y economico: respuesta a preguntas sobre mercados, conceptos economicos e instrucciones del sector.
- Soporte bilingue ingles y chino (en, zh), segun los tags del repositorio.
- Tool calling / function calling: presumiblemente heredado del modelo base Llama 3.1 Instruct, aunque no se documenta explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este fine-tune concreto.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Consultas financieras especializadas: el modelo puede responder preguntas sobre conceptos economicos y terminologia financiera en ingles y chino, aprovechando el ajuste sobre IndustryInstruction_Finance-Economics.
- Generacion de resumenes de documentos economicos: con la ventana de contexto de 128.000 tokens del modelo base, puede procesar informes extensos y extraer puntos clave, siempre que se valide la calidad tras el fine-tune.
- Asistencia en analisis de mercado: como generador de borradores de comentarios o explicaciones sobre indicadores economicos, con supervision humana obligatoria.
- Chatbot de atencion en el sector financiero: conversaciones multi-turno en ingles o chino para resolver dudas de productos y conceptos, integrable via vLLM o TGI.
- Generacion de material formativo: creacion de explicaciones y ejercicios sobre economia y finanzas para plataformas educativas.
- Prototipado rapido de aplicaciones financieras: al partir de un modelo de 8B ampliamente soportado, permite desplegar un asistente de dominio en hardware asequible sin entrenamiento adicional.
- Extraccion de entidades y clasificacion de textos financieros: con prompts adecuados, puede estructurar informacion de noticias o informes, aunque requiere validacion por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache; en la practica se recomiendan 20-24 GB.
- Cuantizacion en 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 con contexto limitado, y en GPUs de 8-12 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (mediante conversion a GGUF), Transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finance-llama3_1_8B_instruct | 8,03 B | 128.000 (heredado) | Finanzas/economia (en, zh) | llama3.1 | Gated en HF, 0 descargas |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03 B | 128.000 | General | llama3.1 | Publico en HF, ampliamente usado |
| Modelos financieros de 7-8B de la comunidad (p. ej. fine-tunes sobre Mistral o Llama) | ~7-8 B | variable | Finanzas | variable | variable |

La comparacion directa con alternativas financieras especificas no esta disponible en la informacion proporcionada; el referente mas claro es el propio modelo base, del que este fine-tune hereda arquitectura y licencia pero del que no se han publicado metricas comparativas de mejora en dominio financiero.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado en un dominio donde los datos deben ser exactos: no debe usarse como fuente de verdad financiera sin verificacion.
- No se han publicado evaluaciones que demuestren mejora real sobre el modelo base en tareas financieras; el ajuste puede degradar capacidades generales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (incluida la clausula de nomenclatura "Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales), pero requiere revision legal.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Repositorio practicamente sin adopcion (0 descargas, 4 likes): no hay evidencia de la comunidad sobre su calidad ni soporte a largo plazo.
- No se documenta el proceso de entrenamiento (datos, hiperparametros, alineacion), lo que dificulta auditar sesgos o comportamientos indeseados.
- No apto para asesoramiento financiero real sin supervision humana y cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/Finance-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset BAAI/IndustryInstruction_Finance-Economics: https://huggingface.co/datasets/BAAI/IndustryInstruction_Finance-Economics
- Dataset BAAI/IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
