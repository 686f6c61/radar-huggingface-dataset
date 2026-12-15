# ulanvamos/kumru-2b-tr-autocomplete-gguf

## Resumen

Kumru-2B Turkish Autocomplete (GGUF) es una colección de builds cuantizados en formato GGUF derivados del modelo base vngrs/Kumru-2B-Base, publicados por el usuario ulanvamos. El objetivo declarado es la autocompletación de siguiente palabra y multi-palabra en turco con baja latencia, cubriendo chat, correo formal, turco general y cambio de código técnico TR+EN. Los pesos se obtienen mediante Weight-Space Programming (WSP) y ajuste LoRA, con variantes adicionales podadas y destiladas.

El modelo está pensado para integrarse en aplicaciones de escritorio con inferencia local, en concreto la app Windows tr-autocomplete escrita en Rust, que combina un Tier-1 de morfología/N-gram turco, Kumru-2B WSP y un sistema Auto-RAG basado en Bilge-embedding-1B. La relevancia actual radica en que demuestra un flujo de compresión agresivo (pruning, destilación, imatrix calibrada en turco) que permite ejecutar un modelo de 2B parámetros en GPUs de consumo con 6 GB de VRAM.

El repositorio ocupa 12,3 GB e incluye siete variantes GGUF con cuantizaciones Q4_K_M, IQ4_XS, Q5_K_M y Q8_0, con tamaños de archivo entre 1,05 GB y 2,35 GB. La licencia es Apache-2.0 y los idiomas soportados son turco e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base vngrs/Kumru-2B-Base, 18 capas; variante Mini-15L con 15 capas) |
| Parámetros totales | 2,38B (18L) / 2,03B (Mini-15L podado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 512) |
| Tipos de cuantización | Q4_K_M, IQ4_XS, Q5_K_M, Q8_0 (con imatrix calibrada en turco en las variantes WSP) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de vngrs/Kumru-2B-Base, un transformer decoder-only de 18 capas y 2,38B parámetros. Sobre esa base se aplican dos técnicas: Weight-Space Programming (WSP), descrita como un ajuste en el espacio de pesos sin retropropagación (zero-backprop), y un ajuste LoRA sobre 116K muestras en turco. Las variantes WSP v3 emplean una imatrix calibrada específicamente en turco para mejorar la cuantización de las capas sensibles.

La variante Mini-15L añade poda de 3 capas (de 18 a 15, quedando en 2,03B parámetros) y destilación, de modo que el modelo resultante, pese a ser más pequeño, supera al base 18L original en los benchmarks declarados. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Autocompletación de siguiente palabra y multi-palabra en turco, con modo de finalización orientado a texto corto.
- Cobertura de registros: chat, correo formal, turco general y cambio de código técnico TR+EN.
- Generación de texto general en turco e inglés (el tag conversational está presente en el repo).
- Integración con llama.cpp y llama-server para inferencia local.
- Uso como componente de un pipeline híbrido con morfología/N-gram y Auto-RAG en la app tr-autocomplete.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de escritorio en Windows: el modelo se carga en llama.cpp dentro de la app tr-autocomplete y predice la siguiente palabra o frase en cualquier campo de texto del sistema, aprovechando su baja latencia (P50 de 49,88 ms en Q8_0 sobre RTX 4050 Laptop) para no interrumpir la escritura.
- Redacción de correo formal en turco: la variante Q4_K_M con imatrix turca ofrece el mejor Top-1 (50,0%) en el holdout de 25 correos, por lo que es adecuada para sugerencias en clientes de correo con registro formal.
- Asistencia en documentación técnica TR+EN: el modelo está entrenado para cambio de código entre turco e inglés, lo que permite autocompletar comentarios y cadenas en repositorios con documentación mixta.
- Integración en IDE o editor de código para texto en turco: mediante llama-server expuesto en localhost:8080, un plugin puede consultar sugerencias sin salir del equipo del desarrollador.
- Sistemas con VRAM limitada: la variante Mini-15L IQ4_XS (1,05 GB de archivo, 1.189 MiB de VRAM en RTX 4050 Laptop) permite desplegar autocompletado en portátiles con 6 GB de VRAM o menos.
- Búsqueda y recuperación aumentada en local: combinado con Bilge-embedding-1B en el pipeline Auto-RAG de tr-autocomplete, el modelo puede generar sugerencias contextualizadas a partir de documentos personales del usuario sin enviar datos a la nube.
- Evaluación de técnicas de compresión: el repo sirve como referencia reproducible de WSP, pruning y destilación sobre un modelo 2B, útil para investigadores que quieran comparar cuantizaciones con imatrix específica de idioma.

## Benchmarks y rendimiento

Evaluación sobre 100 frases turcas no vistas (25 chat, 25 correo, 25 técnico TR+EN, 25 general):

| Modelo | Parámetros / capas | Top-1 | Top-3 | Top-5 | MRR | Guard PPL |
|---|---:|---:|---:|---:|---:|---:|
| Kumru-2B-Base (baseline) | 2,38B / 18L | 44,0% | 62,0% | 67,0% | 0,524 | 24,00 |
| Kumru-2B WSP (zero-backprop, 18L) | 2,38B / 18L | 50,0% | 69,0% | 75,0% | 0,597 | 25,29 |
| Kumru-Mini-15L WSP (podado + destilado) | 2,03B / 15L | 47,0% | 64,0% | 73,0% | 0,570 | 26,32 |

Huella en runtime (RTX 4050 Laptop, 6 GB VRAM):

| Build | Tamaño de archivo | VRAM |
|---|---:|---:|
| 18L WSP Q4_K_M | 1,36 GB | 1.501 MiB |
| Mini-15L WSP IQ4_XS | 1,05 GB | 1.189 MiB |
| 18L Q8_0 | 2,35 GB | 2.465 MiB (P50 49,88 ms / P95 59,21 ms) |

## Requisitos de hardware

- VRAM estimada: entre 1.189 MiB (Mini-15L IQ4_XS) y 2.465 MiB (18L Q8_0) según la variante, medido en RTX 4050 Laptop con 6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para las variantes Q4_K_M e IQ4_XS; para Q8_0 se recomienda al menos 3 GB libres. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en RTX 4050 Laptop (6 GB) y previsiblemente en cualquier GPU con 4 GB o más; no se especifican requisitos para GPUs integradas.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 -c 512), la app de escritorio tr-autocomplete (daemon.exe) y cualquier runtime compatible con GGUF.
- Latencia y throughput: P50 de 49,88 ms y P95 de 59,21 ms para 18L Q8_0 en RTX 4050 Laptop; no se publican cifras para las demás variantes ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 (holdout turco) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kumru-2B WSP 18L (este repo) | 2,38B | no disponible | 50,0% | Apache-2.0 | GGUF en HF |
| Kumru-Mini-15L WSP | 2,03B | no disponible | 47,0% | Apache-2.0 | GGUF en HF |
| vngrs/Kumru-2B-Base | 2,38B | no disponible | 44,0% | no disponible en la información | HF (base) |

No se dispone de datos de benchmarks frente a modelos de autocompletado de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes del propio linaje Kumru.

## Limitaciones y advertencias

- El modelo está especializado en autocompletado en turco; su uso como modelo conversacional general no está validado en los benchmarks publicados.
- Solo cubre turco e inglés; no hay soporte declarado para otras lenguas.
- La longitud de contexto no está especificada y el ejemplo de uso limita la ventana a 512 tokens, lo que restringe tareas de contexto largo.
- Los benchmarks se basan en un holdout de 100 frases, una muestra pequeña que puede no reflejar el rendimiento en dominios muy distintos.
- La Guard PPL empeora ligeramente respecto al baseline (25,29 y 26,32 frente a 24,00), lo que sugiere una posible pérdida de fluidez en la distribución de referencia.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en producción más allá de las métricas reportadas.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base vngrs/Kumru-2B-Base, no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ulanvamos/kumru-2b-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Aplicación de escritorio tr-autocomplete: https://github.com/ulanvamos/tr-autocomplete
