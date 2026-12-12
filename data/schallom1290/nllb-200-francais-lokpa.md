# Schallom1290/nllb-200-francais-lokpa

## Resumen

El modelo `Schallom1290/nllb-200-francais-lokpa` es un ajuste fino (fine-tuning) de `facebook/nllb-200-distilled-600M` especializado en la traducción bidireccional entre francés y lokpa (lukpa, código ISO 639-3 `dop`), una lengua gur hablada en el departamento de Donga (Benín) y en Togo, emparentada con el kabiyè. Lo desarrolla Schallom Awolou, con base en Parakou (Benín), y su motivación es cubrir un par de lenguas de muy bajos recursos que los modelos multilingües generalistas tratan de forma marginal.

Técnicamente es un transformer encoder-decoder seq2seq de la familia M2M-100 (arquitectura `m2m_100`), con 615.072.768 parámetros totales y pesos en safetensors. Al derivar de la variante destilada de NLLB-200, hereda su tokenizador SentencePiece multilingüe y su esquema de control por identificadores de idioma, pero añade un código de lengua propio para el lokpa (`dop_Latn`), cuyo embedding se inicializó a partir del kabiyè (`kbp_Latn`).

Su relevancia es doble: por un lado, demuestra una receta reproducible para crear pares de traducción en lenguas africanas de bajos recursos a partir de corpus alineados de pequeño tamaño; por otro, publica métricas separadas dentro y fuera del dominio bíblico, lo que permite calibrar con honestidad su utilidad real. La licencia CC BY-NC 4.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (familia M2M-100, `m2m_100`) |
| Parametros totales | 615.072.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (NLLB-200 usa posiciones sinusoidales con ventana de 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se documentan GGUF, ONNX ni otras variantes) |
| Idiomas soportados | francés (`fra_Latn`) y lokpa/lukpa (`dop_Latn`) como par principal; el tokenizador heredado cubre los 200 idiomas de NLLB-200 |
| Licencia | cc-by-nc-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/nllb-200-distilled-600M`, un seq2seq transformer con encoder y decoder de 12 capas cada uno, atención multi-cabeza estándar y embeddings de tokens compartidos entre entrada y salida. Sobre esa base se realizó un ajuste fino supervisado para el par francés-lokpa, con la innovación de reservar un identificador de lengua dedicado (`dop_Latn`) e inicializar su embedding desde el del kabiyè (`kbp_Latn`), lo que aprovecha el parentesco filogenético entre ambas lenguas gur para arrancar el entrenamiento con una representación no aleatoria.

Los datos de entrenamiento son textos bíblicos en lokpa procedentes de SIL (licencia CC BY-NC-ND), alineados versículo a versículo con versiones francesas, más algunas frases institucionales de DEDRAS. La normalización aplicada es Unicode NFC con la sustitución `ǝ` → `ə`. El particionado train/val/test agrupa versículos para evitar fuga de información entre splits, y las frases de DEDRAS ajenas a la Biblia se excluyen explícitamente del entrenamiento, reservándose como conjunto de evaluación fuera de dominio. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO (poco habituales en traducción automática supervisada).

## Capacidades

- Traducción automática bidireccional francés → lokpa y lokpa → francés, con control explícito del idioma origen y destino mediante `src_lang` y `forced_bos_token_id`.
- Decodificación por búsqueda en haz (`num_beams=4` en los ejemplos del autor), con generación limitada a 128 tokens nuevos por defecto.
- Manejo de ortografía lokpa con caracteres especiales (ə, Ɩ, ɛ, ʋ) gracias a la normalización Unicode NFC aplicada en los datos.
- Herencia del tokenizador multilingüe de NLLB-200, lo que permite en principio usar otros pares de la familia, aunque sin garantías de calidad tras el ajuste fino.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think): es un modelo puramente de traducción.

## Casos de uso

- Traducción de textos religiosos y litúrgicos: es el dominio nativo del modelo, con chrF++ de 40,7 en francés → lokpa y 43,3 en sentido inverso sobre el conjunto de test bíblico, por lo que es adecuado para digitalizar, revisar o alinear material eclesial ya existente.
- Preservación lingüística y archivo digital: permite generar borradores de traducción de material documental en lokpa hacia francés para catalogación, con revisión humana posterior obligatoria.
- Apoyo a la traducción comunitaria: un traductor nativo puede usar el modelo como borrador asistido (postedición) para reducir el tiempo por versículo o párrafo, aprovechando la coherencia de estilo que ha aprendido del corpus.
- Investigación en lenguas de bajos recursos: sirve como punto de partida y referencia para experimentos de transferencia entre lenguas gur (kabiyè → lokpa), comparando estrategias de inicialización de embeddings.
- Evaluación de robustez fuera de dominio: el propio autor publica métricas con frases institucionales de DEDRAS (chrF++ 30,1 y 34,8; BLEU 9,6 y 15,0), lo que lo convierte en un banco de pruebas útil para medir la degradación al salir del registro bíblico.
- Generación de pares de entrenamiento sintéticos: las salidas del modelo, filtradas y revisadas por hablantes nativos, pueden alimentar iteraciones posteriores del propio corpus lokpa, que es escaso.
- Educación y alfabetización: con revisión previa, puede apoyar la producción de materiales bilingües francés-lokpa para escuelas locales, aunque el vocabulario moderno (salud, administración, tecnología) es una debilidad conocida.

## Benchmarks y rendimiento

| Conjunto | Dirección | chrF++ | BLEU |
|---|---|---|---|
| Test (Biblia) | fr → lokpa | 40,7 | 17,5 |
| Test (Biblia) | lokpa → fr | 43,3 | 24,2 |
| Fuera de dominio (DEDRAS) | fr → lokpa | 30,1 | 9,6 |
| Fuera de dominio (DEDRAS) | lokpa → fr | 34,8 | 15,0 |

No se han publicado en la información disponible comparaciones directas con otros sistemas (NLLB-200 base, Google Translate, modelos específicos de lenguas gur) ni resultados en benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de traducción.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 2,5 GB solo para pesos (615 M de parámetros × 4 bytes), más activaciones y caché de atención; en la práctica, unos 4-6 GB para inferencia con lotes pequeños.
- En fp16/bf16: alrededor de 1,3 GB de pesos, con un consumo total típico de 2-4 GB.
- En cuantización de 8 bits: en torno a 0,7-1 GB de pesos; en 4 bits, aproximadamente 0,4 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no valores publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna sirve. Cabe holgadamente en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090; también en GPUs de 8 GB como RTX 3070 o RTX 4060. Para despliegue en servidor, A100, H100, L4 o T4 son sobredimensionadas pero válidas para alto throughput.
- CPU: es viable en inferencia por CPU con lotes de una frase, aunque con latencia notablemente mayor; el tamaño de 615 M lo hace manejable.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (ruta documentada por el autor), `text-generation-inference` no aplica directamente por ser seq2seq, y `vLLM` no soporta de forma nativa esta arquitectura en todas sus versiones. Para CPU se puede exportar a ONNX o usar `optimum`; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schallom1290/nllb-200-francais-lokpa | 615 M | no disponible | fr, dop (base de 200) | CC BY-NC 4.0 | Hugging Face, 48 descargas |
| facebook/nllb-200-distilled-600M | 615 M | 512 tokens (ventana estándar de la familia) | 200 | CC BY-NC 4.0 | Hugging Face, ampliamente usado |
| facebook/nllb-200-1.3B | 1,3 B | 512 tokens | 200 | CC BY-NC 4.0 | Hugging Face |
| facebook/m2m100_418M | 418 M | 1024 tokens | 100 | MIT | Hugging Face |

Frente a NLLB-200 destilado sin ajustar, este modelo aporta un identificador de lengua dedicado para el lokpa y un dominio entrenado específico, a costa de perder generalidad y de heredar la misma licencia no comercial. Frente a M2M-100 418M, la diferencia clave es la cobertura del lokpa (M2M-100 no lo incluye como lengua propia) y la licencia MIT de M2M-100, más permisiva. No se dispone de comparaciones de calidad publicadas entre estos sistemas para el par francés-lokpa.

## Limitaciones y advertencias

- Sesgo de dominio severo: los datos son mayoritariamente bíblicos, por lo que el modelo tiende a producir estilo bíblico incluso en contextos que no lo requieren, y su vocabulario moderno (salud, escuela, tecnología, administración) es deficiente, como reconoce el propio autor.
- Degradación medible fuera de dominio: el BLEU cae de 17,5 a 9,6 en francés → lokpa al pasar del test bíblico a frases institucionales, una pérdida de más del 45 %.
- Riesgo de alucinación y de fluidez engañosa: al ser un modelo pequeño ajustado con un corpus reducido, puede generar salidas gramaticalmente plausibles pero semánticamente incorrectas; toda traducción debe ser revisada por un hablante nativo antes de difundirse.
- Licencia no comercial: CC BY-NC 4.0, heredada del modelo base NLLB-200 y agravada por la licencia CC BY-NC-ND de los textos bíblicos de SIL usados en el entrenamiento. Queda excluido cualquier uso comercial, incluida la integración en productos o servicios de pago.
- Cobertura lingüística limitada: solo se garantiza calidad en el par francés-lokpa; otros pares del tokenizador NLLB-200 no han sido validados tras el ajuste fino.
- Longitud de contexto no documentada: no se especifica en la model card, por lo que conviene asumir el límite estándar de la familia (512 tokens) y no introducir documentos largos sin truncado.
- Trazabilidad y mantenimiento: el repositorio tiene 48 descargas y 0 likes, sin señales de comunidad ni de mantenimiento continuado; el autor pide contribuciones (frases cotidianas, revisiones, grabaciones) para mejorar el corpus.
- Ausencia de datos sobre sesgos sociales: no se documenta ninguna evaluación de sesgos de género, religión o registro, algo relevante dado el origen confesional del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Schallom1290/nllb-200-francais-lokpa
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Paper de NLLB-200 (No Language Left Behind): https://arxiv.org/abs/2207.04672
- Repositorio de referencia de NLLB en fairseq: https://github.com/facebookresearch/fairseq/tree/nllb
- Paper de M2M-100 (arquitectura base): https://arxiv.org/abs/2010.11125
- Documentación de transformers para M2M-100/NLLB: https://huggingface.co/docs/transformers/model_doc/nllb
- No se han encontrado en la información disponible enlaces a papers, blogs, demos o repositorios adicionales específicos de este ajuste fino.
