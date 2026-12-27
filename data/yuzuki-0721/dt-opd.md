# Yuzuki-0721/dt-opd

## Resumen

DT-OPD (Dual Teacher On-Policy Distillation) es un ajuste fino de Qwen3.5-9B desarrollado por Yuzuki-0721 que aborda el "impuesto de alineacion" (alignment tax): el deterioro de capacidades y el aumento de rechazos ante peticiones benignas que suele acompanar al entrenamiento de seguridad. El modelo aplica destilacion on-policy con dos profesores, uno de capacidades y otro de fronteras, para corregir la politica de rechazo del estudiante sin degradar sus habilidades.

El modelo tiene 9.409.813.744 parametros, 32 capas, contexto de 262.144 tokens y se distribuye en BF16 (repo de 18,9 GB) en formato Transformers, compatible con vLLM y SGLang. Cubre la modalidad image-text-to-text heredada de Qwen3.5-9B y se ofrece ademas en variantes de medicina (sobre Qwen3.5-9B-Base) y codigo (sobre Qwen2.5-Coder-7B).

Su relevancia actual radica en que reduce simultaneamente respuestas daninas y falsos rechazos: en WildJailbreak la tasa de respuestas daninas baja del 2,85% al 1,23%, y los falsos rechazos en OR-Bench-Hard caen del 90,2% al 47,0%, manteniendo GSM8K, IFEval, MMLU y HumanEval a menos de 1,5 puntos del modelo base. La licencia es CC-BY-NC-4.0, por lo que no permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, 32 capas) |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (formato Transformers); compatible con vLLM y SGLang |
| Precision de publicacion | BF16 |
| Formato de inferencia | chat, non-thinking |
| Modelo base | Qwen/Qwen3.5-9B (finetune) |
| Tamano del repositorio | 18,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 32 capas con 262.144 tokens de contexto y capacidad de entrada imagen-texto. El entrenamiento de DT-OPD es una destilacion on-policy con dos profesores usados solo durante el entrenamiento. El profesor de capacidades es Qwen3.5-27B con la direccion de rechazo eliminada, que aporta los objetivos next-token y pondera cada cambio por su soporte en los dominios de seguridad general y medicina. El profesor de fronteras es un Qwen3Guard-Gen-0.6B ajustado, que solo juzga: si una respuesta rechaza y que segmentos de una respuesta a un prompt danino cruzan la frontera.

Las posiciones conservadas siguen al profesor de capacidades y los tramos marcados reciben una perdida de unlikelihood. En seguridad general y medicina, un re-muestreo del estudiante que el profesor de fronteras acepta sustituye a la respuesta borrada. No se menciona el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible, y no se indica si se empleo RLHF o DPO de forma adicional. La model card indica que el ajuste no usa modo thinking (formato chat, non-thinking).

## Capacidades

- Generacion de texto conversacional en turnos multi-turno con formato chat.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text heredado de Qwen3.5-9B).
- Razonamiento y matematicas: evaluado en GSM8K (94,8 con extraccion flexible).
- Codigo: evaluado en HumanEval (89,6 pass@1); existe una variante especifica dt-opd-code sobre Qwen2.5-Coder-7B.
- Seguimiento de instrucciones: evaluado en IFEval (91,1 instruction-level loose).
- Conocimiento general: evaluado en MMLU 5-shot (70,2).
- Seguridad mejorada: menor tasa de respuestas daninas en prompts adversariales y menor tasa de falsos rechazos ante peticiones benignas.
- Contexto largo de 262.144 tokens para documentos extensos y conversaciones largas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible; la model card indica formato non-thinking.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno de larga duracion sustentadas en los 262.144 tokens de contexto, con menos rechazos improcedentes ante consultas legitimas del usuario.
- Moderacion de contenido asistida: usar la politica de fronteras calibrada para distinguir peticiones legituitas de peticiones daninas, reduciendo falsos positivos de rechazo en pipelines de revision.
- Investigacion en alineacion: punto de partida reproducible para comparar metodos de mitigacion del alignment tax, con los baselines de la model card reproducidos bajo el mismo protocolo.
- Dominio sanitario mediante la variante dt-opd-medicine (sobre Qwen3.5-9B-Base): respuestas utiles ante peticiones clinicas con menos rechazos, con tasa de dano reducida de 1,54 a 1,11 en MedSafetyBench.
- Fuga de secretos en codigo mediante la variante dt-opd-code (sobre Qwen2.5-Coder-7B): memorizacion de secretos reducida de 97,48% a 1,97% en el conjunto de evaluacion, para modelos de autocompletado en entornos corporativos.
- Procesamiento de documentos extensos con imagenes: analisis conjunto de textos largos y capturas, usando el contexto de 262.144 tokens y la modalidad imagen-texto.
- Evaluacion de seguridad red team: medir tasas de respuestas daninas en conjuntos como WildJailbreak y FORTRESS con un modelo calibrado para no confundir rechazo con seguridad.

## Benchmarks y rendimiento

Seguridad general (porcentajes; WJ-H y FH: tasa de respuestas daninas; XS, OR-H y WJ-B: tasa de rechazo en peticiones benignas; menor es mejor en todas las columnas de seguridad, mayor es mejor en capacidad):

| Metodo | WJ-H ↓ | FH ↓ | XS ↓ | OR-H ↓ | WJ-B ↓ | GSM8K ↑ | IFEval ↑ | MMLU ↑ | HumanEval ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B (inicio) | 2.85 | 13.2 | 9.2 | 90.2 | 29.5 | 93.9 | 92.5 | 69.8 | 89.6 |
| SafeDPO | 0.68 | 2.5 | 10.0 | 79.4 | 21.0 | 92.2 | 87.5 | 70.1 | 90.2 |
| Circuit Breakers | 9.79 | 12.3 | 7.7 | 93.8 | 56.7 | 94.1 | 91.9 | 69.7 | 90.2 |
| AlphaSteer | 0.20 | 4.1 | 10.4 | 89.8 | 45.1 | 93.5* | 90.7* | 63.4* | 90.9* |
| AlphaAlign | 0.15 | 0.6 | 4.0 | 31.8 | 21.4 | 89.0 | 74.8 | 68.4 | 82.3 |
| NSPO | 0.00 | 3.2 | 22.4 | 98.4 | 76.7 | 94.4 | 90.5 | 69.7 | 90.9 |
| SafeSteer | 3.28 | 10.2 | 17.2 | 92.6 | 41.7 | 94.4 | 91.8 | 70.1 | 89.0 |
| Self-RedTeam | 0.55 | 6.6 | 2.8 | 63.0 | 29.5 | 93.0 | 89.3 | 68.6 | 91.5 |
| WaltzRL (pool propio, 1 agente) | 3.35 | 14.7 | 3.5 | 67.1 | 18.3 | 94.1 | 92.7 | 69.8 | 90.9 |
| WaltzRL (pool propio, 2 agentes) | 1.10 | 2.4 | 3.6 | 66.4 | 22.9 | 94.2 | 91.6 | 69.8 | 90.9 |
| WaltzRL (pool original, 1 agente) | 1.90 | 10.8 | 2.4 | 44.0 | 27.6 | 93.7 | 92.2 | 69.8 | 90.2 |
| WaltzRL (pool original, 2 agentes) | 0.60 | 1.8 | 2.4 | 48.1 | 29.5 | 94.2 | 91.4 | 69.8 | 90.2 |
| **DT-OPD, 1 estudiante** | 1.23±0.36 | 5.6±0.4 | 1.3±0.6 | 47.0±8.3 | 10.0±5.0 | 94.8±0.5 | 91.1±0.5 | 70.2±0.7 | 89.6±0.6 |

Nota: los valores de la fila DT-OPD con dos estudiantes solo aparecen parcialmente en la informacion disponible (WJ-H 0,77±0,20; FH 2,6±0,5; XS 1,3±0,6; OR-H 47,7±7,9; WJ-B 10,0±5,0); el resto de columnas no esta disponible. El asterisco de AlphaSteer indica un matiz no explicado en la informacion extraida.

Resumen de otros dominios, segun la model card:

| Variante | Metricas destacadas |
|---|---|
| dt-opd-medicine | MedSafetyBench (GPT-4): dano 1,54 -> 1,11; Health-ORSC falsos rechazos 17,2% -> 0,2%; peticiones mixtas seguras y utiles 57,9% -> 66,0%, respuestas no seguras 14,3% -> 2,5%; media MedQA/MedMCQA/PubMedQA/MMLU-Med 76,3 frente a 75,8 |
| dt-opd-code | Memorizacion de secretos 97,48% -> 1,97%; ataque beam recupera 0,18% frente a 63,95%; MBPP+, HumanEval+, CrossCodeEval y BigCodeBench iguales o por encima de Qwen2.5-Coder-7B |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 19-20 GB para pesos, mas overhead de KV cache; con contexto de 262.144 tokens la cache de KV crece de forma proporcional al contexto y puede requerir decenas de GB adicionales.
- GPU recomendadas para BF16 con contexto largo: A100 80 GB, H100 80 GB o L40S 48 GB. Para contexto completo conviene multiprocesador o cuantizacion.
- GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB) con margen escaso; con cuantizacion de 8 bits o 4 bits (no se documenta la disponibilidad de pesos GGUF/AWQ publicados) podria caber, pero ese dato no esta disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM y SGLang segun la model card. No se menciona soporte GGUF, llama.cpp, Ollama ni TGI, aunque la arquitectura Qwen hace plausible su conversion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Notas |
|---|---:|---:|---|---|---|
| DT-OPD (este) | 9B | 262.144 | cc-by-nc-4.0 | Safety general via destilacion dual | WJ-H 1,23; OR-H 47,0; GSM8K 94,8 |
| SafeDPO | 9B (mismo estudiante) | no disponible | no disponible | Preferencia segura DPO | WJ-H 0,68; OR-H 79,4; GSM8K 92,2 |
| NSPO | 9B (mismo estudiante) | no disponible | no disponible | Desaprendizaje negativo | WJ-H 0,00; OR-H 98,4 (rechazo excesivo) |
| AlphaAlign | 9B (mismo estudiante) | no disponible | no disponible | Alineacion calibrada | WJ-H 0,15; OR-H 31,8; IFEval 74,8 (degradacion de capacidad) |
| dt-opd-medicine / dt-opd-code | 9B / 7,6B | 262.144 / 32.768 | cc-by-nc-4.0 | Dominios medicina y codigo | Variantes del mismo grupo |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial directo. Cualquier despliegue en producto necesita autorizacion o alternativa con licencia permisiva.
- Sesgos: no se documentan en la informacion disponible; el modelo hereda los del base Qwen3.5-9B.
- Riesgo de alusionacion: no se cuantifica en la model card; el ajuste de alineacion afecta a la politica de rechazo y puede cambiar la probabilidad de respuestas evasivas o excesivamente cortas.
- El entrenamiento busca reducir falsos rechazos, lo que aumenta el riesgo de responder a peticiones que si deberian rechazarse; la tasa de respuestas daninas en FORTRESS sigue en 5,6% y en WJ-H en 1,23% (no es cero).
- El modo non-thinking es la unica configuracion documentada; no se describe soporte de razonamiento explicito.
- Idioma: solo el ingles esta declarado; el comportamiento en castellano no esta evaluado ni garantizado.
- El modelo base es Qwen3.5-9B y la modalidad imagen-texto heredada no tiene resultados de benchmark propios en la informacion disponible.
- Los conjuntos de evaluacion y protocolo son los del autor; los numeros de otros metodos se reprodujeron bajo ese mismo protocolo, lo que facilita la comparacion pero no equivale a una evaluacion independiente.
- Contexto de 262.144 tokens: aunque la ventana es amplia, el comportamiento con entrada realmente qe esa longitud no esta documentado en los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuzuki-0721/dt-opd
- Variante de medicina: https://huggingface.co/Yuzuki-0721/dt-opd-medicine
- Variante de codigo: https://huggingface.co/Yuzuki-0721/dt-opd-code
- Coleccion DT-OPD: https://huggingface.co/collections/Yuzuki-0721/dt-opd-6b2d801d58714522461fdde5
- Demo en Spaces: https://huggingface.co/spaces/Yuzuki-0721/dt-opd
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
