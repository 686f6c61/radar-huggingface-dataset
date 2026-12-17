# SamJoshua/qwen2.5-coder-1.5b-sec-rlvr-nothink-GGUF

## Resumen

`qwen2.5-coder-1.5b-sec-rlvr-nothink-GGUF` es la distribucion en formato GGUF del modelo `SamJoshua/qwen2.5-coder-1.5b-sec-rlvr-nothink`, un derivado de Qwen2.5-Coder-1.5B ajustado por SamJoshua para tareas de seguridad defensiva. El modelo parte de la base de Qwen2.5-Coder-1.5B (arquitectura transformer decoder-only de 1.543.714.304 parametros) y se somete a un post-entrenamiento en tres fases: continuacion de pre-entrenamiento (CPT) sobre texto de ciberseguridad, ajuste supervisado (SFT) y aprendizaje por refuerzo con GRPO usando recompensas verificables.

Su proposito es cubrir tareas concretas de analisis de seguridad: mapear descripciones de CVE a categorias CWE, explicar la causa raiz de una vulnerabilidad y realizar una primera revision de codigo seguro. La relevancia practica del modelo reside en que, con solo 1.5B de parametros, cabe en un portatil y se ejecuta en CPU, ofreciendo resultados competitivos frente a modelos de 8B en tareas de inteligencia de amenazas (CTI: 65,8% frente al 66,0% de Foundation-Sec-8B-Instruct).

Esta ficha describe la variante cuantizada en GGUF, orientada a despliegue local con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B, un modelo denso de 1.543.714.304 parametros. Sobre esa base, el autor aplico un pipeline de post-entrenamiento especifico para seguridad defensiva: primero una fase de CPT con texto de ciberseguridad, despues SFT y finalmente GRPO (Group Relative Policy Optimization) con recompensas verificables. El sufijo "nothink" del nombre indica que el modelo no emplea un modo de razonamiento explicito con etiquetas think, sino generacion directa.

El entrenamiento se realizo a traves de la plantilla de chat del modelo, y la model card advierte que los prompts en modo de completado sin formato chat obtienen puntuaciones mucho peores. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles de la recompensa verificable usada en GRPO.

## Capacidades

- Generacion de texto en ingles orientada a ciberseguridad defensiva.
- Mapeo de descripciones de CVE a categorias CWE con justificacion breve.
- Explicacion de la causa raiz de bugs y vulnerabilidades.
- Revision de codigo seguro de primera pasada.
- Tareas pequenas de programacion en Python.
- Soporte de conversacion multi-turno via plantilla de chat.
- Generacion de codigo evaluada con HumanEval+ y MBPP+.
- No se indica soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Triage de vulnerabilidades en un pipeline de seguridad: el modelo recibe descripciones de CVE y devuelve la categoria CWE asociada con una justificacion de una linea, sirviendo como primera capa de clasificacion automatica antes de la revision manual.
- Revision de codigo seguro en pre-commit o CI: al ejecutarse en CPU con Q4_K_M, puede integrarse en hooks locales para senalar patrones de codigo inseguro en diffs antes de que lleguen a revision humana.
- Explicacion de causa raiz en informes de bug: dado un fragmento de codigo y una descripcion del fallo, el modelo puede generar una explicacion del origen de la vulnerabilidad que acelere el analisis del equipo.
- Asistente local de consulta sobre inteligencia de amenazas: al caber en un portatil, permite consultar y resumir texto de threat intelligence sin enviar datos a servicios externos.
- Automatizacion de tareas pequenas de Python en entornos con requisitos de privacidad: generacion y correccion de scripts cortos ejecutables en local con llama.cpp u Ollama.
- Formacion y concienciacion en seguridad: el modelo puede generar explicaciones didacticas de vulnerabilidades concretas a partir de su descripcion CVE/CWE para materiales internos de formacion.

## Benchmarks y rendimiento

Resultados publicados en la model card para los pesos en precision completa con decodificacion greedy (los archivos cuantizados no se reevaluaron):

| Modelo | Parametros | CTI (lenient) | MBPP+ (chat) | HumanEval+ (chat) |
|---|---|---|---|---|
| Este modelo | 1.5B | 65,8% | 64,6% | 59,1% |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 45,2% | 63,0% | 64,6% |
| Foundation-Sec-8B-Instruct | 8B | 66,0% | 52,1% | 55,5% |

CTI corresponde a 400 prompts de threat intelligence reservados; las etiquetas provienen del acuerdo entre R1 y o1, no de anotacion humana. El modelo mejora claramente a su base Instruct en CTI (+20,6 puntos) y en MBPP+ (+1,6 puntos), pero queda por debajo en HumanEval+ (-5,5 puntos). Frente a Foundation-Sec-8B-Instruct, iguala practicamente en CTI con un sexto de los parametros y supera en MBPP+ y HumanEval+.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (archivo de 0,99 GB), 1,65 GB con Q8_0 y 3,09 GB con f16, mas el overhead de contexto.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, incluso integradas con memoria compartida).
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... -cnv`) y Ollama (`ollama run hf.co/SamJoshua/qwen2.5-coder-1.5b-sec-rlvr-nothink-GGUF:Q4_K_M`). No se documenta soporte especifico de vLLM o TGI para estos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que "funciona en la CPU de un portatil".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI (lenient) | HumanEval+ (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (GGUF) | 1.5B | No disponible | 65,8% | 59,1% | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible | 45,2% | 64,6% | Apache 2.0 | Hugging Face |
| Foundation-Sec-8B-Instruct | 8B | No disponible | 66,0% | 55,5% | No disponible | No disponible |

El modelo se posiciona como alternativa ligera a Foundation-Sec-8B-Instruct para tareas de CTI, con mejor rendimiento en generacion de codigo que el modelo de 8B a cambio de un tamano seis veces menor.

## Limitaciones y advertencias

- Uso exclusivamente defensivo: no fue entrenado ni probado para escribir exploits.
- Con 1.5B de parametros comete errores; la model card recomienda probar cualquier parche que sugiera antes de aplicarlo.
- Solo soporta ingles.
- Debe usarse en modo chat: los prompts de completado sin plantilla de chat obtienen resultados mucho peores.
- Los benchmarks publicados corresponden a los pesos en precision completa; las cuantizaciones GGUF no se reevaluaron, por lo que el rendimiento real puede diferir.
- Las etiquetas del conjunto CTI provienen del acuerdo entre R1 y o1, no de anotacion humana, lo que introduce incertidumbre en esa metrica.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre sesgos especificos del modelo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SamJoshua/qwen2.5-coder-1.5b-sec-rlvr-nothink-GGUF
- Modelo base (pesos completos): https://huggingface.co/SamJoshua/qwen2.5-coder-1.5b-sec-rlvr-nothink
