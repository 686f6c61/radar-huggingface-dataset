# thedhruvsoni/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF es una cuantización GGUF publicada por el usuario thedhruvsoni sobre el fine-tune de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, a su vez derivado de la familia Qwen 3.8 de 27B. El modelo se distribuye como un conjunto de cuantizaciones GGUF (regulares y MTP, con imatrix dual) y una variante adicional denominada "Turbo Brilliance 50x V2 AGI". El autor lo presenta como un modelo multi-etapa orientado a razonamiento, código y escritura creativa, con un modo "Turbo" que reduce el número de tokens de pensamiento entre la mitad y una décima parte respecto al Qwen 3.8 27B original.

La propuesta central es doble: por un lado, un ajuste fino "abliterated/heretic" que elimina los rechazos del modelo base (uncensored); por otro, una optimización explícita del sobre-razonamiento para acelerar la inferencia sin degradar la calidad. El autor afirma que la versión de 8 bits supera los 735 puntos en ARC-C y los 880 en ARC-E, y que la de 4 bits alcanza 719 en ARC-C, cifras que sitúan al modelo, según su model card, en el rango de modelos propietarios como GPT, Claude o Gemini. Estas afirmaciones proceden únicamente del autor y no se han verificado de forma independiente.

El repositorio tiene un tamaño de 492,8 GB, coherente con la publicación de múltiples cuantizaciones de un modelo de 26.896 millones de parámetros. La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, aunque no se detalla en la información disponible qué componente multimodal incorpora realmente el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8), fine-tune multi-etapa; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF regulares y GGUF MTP (imatrix dual); variante "Turbo Brilliance 50x V2 AGI"; precisión completa en bfloat16 en el modelo base |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia a la familia Qwen 3.8 de 27B, un transformer denso de aproximadamente 26,9 mil millones de parámetros. El modelo es el resultado de un pipeline de ajuste fino multi-etapa ("multi-stage tune" y "multi-state merge") aplicado sobre el modelo base de DavidAU, que a su vez parte de Qwen 3.8 27B. Los datasets empleados, según las etiquetas, son `DavidAU/Polar-STRICT-Datasets` y `DavidAU/F451-STRICT-Datasets`. El autor menciona métodos propietarios denominados "COLD FUSION" y "FABLE FUSION 711", sin especificar su funcionamiento técnico.

El ajuste incluye técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para producir una variante "uncensored/heretic", y una optimización específica para reducir el sobre-razonamiento: el modo "Turbo" recorta los tokens de pensamiento entre un 50 % y un 90 % según el caso, manteniendo, según el autor, el detalle de salida. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Las cuantizaciones incluyen variantes con imatrix dual ("DI-MATRIX") y variantes MTP (multi-token prediction), orientadas a mejorar la velocidad de decodificación.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y una variante "Turbo" que reduce los tokens de razonamiento.
- Generación de código: el nombre del modelo incluye "NEO-CODER MAX" y las etiquetas indican uso como coder.
- Escritura creativa, ficción, narrativa y roleplaying en múltiples géneros, según las etiquetas del autor.
- Capacidades multilingües en 16 idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita.
- Pipeline declarado image-text-to-text, lo que sugiere algún soporte de entrada de imagen, aunque no se detalla en la información disponible.
- El autor menciona en la pestaña "community" un rendimiento destacado en tool calling, sin datos verificables en la información proporcionada.
- Variante "uncensored/abliterated": ausencia deliberada de rechazos ante contenido sensible.

## Casos de uso

- Escritura creativa y ficción: el ajuste está orientado explícitamente a narrativa y roleplaying; el modo Turbo reduce el tiempo hasta la primera respuesta útil en sesiones de escritura iterativa, donde el sobre-razonamiento resulta contraproducente.
- Generación de código en local: con 26,9 mil millones de parámetros y cuantizaciones de 4 y 8 bits, puede ejecutarse en estaciones de trabajo con GPU de consumo para autocompletado, refactorización y generación de tests en entornos con requisitos de privacidad.
- Asistente de razonamiento con presupuesto de tokens ajustado: la reducción de tokens de pensamiento (hasta 1/10 según el autor) lo hace adecuado para pipelines donde el coste por token de razonamiento es crítico, como agentes que encadenan muchas llamadas.
- Roleplaying y personajes conversacionales: la variante abliterated evita rechazos en diálogos de ficción con temáticas adultas o violentas, un caso donde los modelos alineados estándar suelen intervenir.
- Prototipado de agentes con tool calling: el autor reporta buen rendimiento en llamadas a herramientas; puede integrarse en frameworks de agentes para tareas multi-paso, aunque conviene validar el comportamiento real antes de producción.
- Traducción y contenido multilingüe: con 16 idiomas declarados, sirve para localización de contenido y atención al cliente en mercados hispanohablantes, árabes o asiáticos.
- Investigación sobre alineación y seguridad: como modelo abliterated, es útil para estudiar el comportamiento de modelos sin rechazos y comparar con sus contrapartes alineadas.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-C (8 bits) | 735 | "144 puntos por encima de Qwen 3.8 27B" según el autor |
| ARC-C (4 bits) | 719 | Cuantización de 4 bits |
| ARC-E (8 bits) | superior a 880 | Zona que el autor atribuye a GPT, Claude y Gemini |
| ARC-C (4 bits) | superior a 718 | — |

El autor afirma que el modelo supera al Qwen 3.8 27B base, al Qwen 3.6 35B-A3B, al Qwen 3.6 27B y al Qwen 3.5 27B en siete benchmarks críticos, pero no se detallan cuáles ni sus valores. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB en cuantización de 4 bits (Q4), 28-30 GB en 8 bits (Q8) y en torno a 54 GB en bfloat16, calculado a partir de los 26,9 mil millones de parámetros.
- GPU recomendadas: A100 40/80 GB o H100 para precisión completa y 8 bits; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4 bits; configuraciones multi-GPU para 8 bits en consumer.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits (Q4_K_M y similares) en tarjetas con 16-24 GB de VRAM; las variantes de 8 bits requieren 32 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI si se convierte a otros formatos, aunque la información disponible no lo confirma.
- Latencia y throughput: no disponibles. El autor afirma que el modo Turbo reduce los tokens de pensamiento y acelera la generación, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B TURBO Heretic NEO-CODER) | 26,9 B | no disponible | Apache 2.0 | GGUF en Hugging Face | Fine-tune abliterated con modo Turbo; benchmarks solo del autor |
| Qwen 3.8 27B (base) | 27 B aprox. | no disponible | Apache 2.0 (según familia Qwen) | Pesos abiertos | Referencia del autor; superado en sus siete benchmarks según la model card |
| Qwen 3.6 27B | 27 B aprox. | no disponible | no disponible | Pesos abiertos | Citado por el autor como superado |
| Qwen 3.6 35B-A3B | 35 B totales, 3 B activos (MoE) | no disponible | no disponible | Pesos abiertos | Citado por el autor como superado; arquitectura MoE frente a densa |

La comparación se basa exclusivamente en las afirmaciones del autor; no se dispone de evaluaciones independientes que permitan contrastar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Los benchmarks provienen únicamente de la model card del autor y no han sido replicados de forma independiente; deben tratarse con cautela.
- Modelo "uncensored/abliterated": no aplica rechazos ante contenido sensible, lo que implica riesgo de generar contenido dañino, ilegal o inexacto sin filtro. No es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la reducción de tokens de razonamiento del modo Turbo, que puede recortar la verificación interna.
- El pipeline declarado es image-text-to-text, pero no se detalla la naturaleza ni la calidad del componente multimodal; conviene verificar su funcionamiento real.
- No se especifica la longitud de contexto soportada, dato crítico para aplicaciones con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets intermedios podrían tener condiciones adicionales no reflejadas en la información disponible; conviene revisar la cadena completa de modelos.
- El repositorio ocupa 492,8 GB por incluir múltiples cuantizaciones; la descarga completa no es necesaria, pero exige seleccionar el archivo adecuado.
- El nombre y las etiquetas del modelo incluyen afirmaciones comerciales ("AGI", "50x", "strongest ever") sin respaldo técnico verificable.
- Idiomas: aunque se declaran 16, no hay evaluación por idioma; el rendimiento en español o tailandés podría ser inferior al del inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thedhruvsoni/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor original (DavidAU): https://huggingface.co/DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Variante 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante 27B no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Variante 180B Qwen3.8 Flash Next Heretic: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Variante 180B Qwen3.8 Flash Next no-Heretic: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
