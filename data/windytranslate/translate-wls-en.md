# WindyTranslate/translate-wls-en

## Resumen

`translate-wls-en` es un modelo de traducción automática neuronal para la dirección wallisiano (`wls`) a inglés (`en`), publicado por WindyTranslate (Windstorm Labs) bajo licencia Apache 2.0. Se trata de un fine-tune con LoRA fusionado sobre el modelo base `Helsinki-NLP/opus-mt-wls-en`, que sigue la arquitectura Marian (transformer encoder-decoder para seq2seq) con 63.507.837 parámetros en total.

El modelo no ha sido entrenado desde cero: WindyTranslate parte de los pesos de Helsinki-NLP, aplica un ajuste LoRA sobre datos de corpus paralelo y fusiona los adaptadores en los pesos base. Según la model card, se modifican 36 de los 254 tensores, con un delta máximo absoluto de 7.200e-05, verificado tensor a tensor frente al original el 26 de julio de 2026.

Su relevancia es limitada pero específica: cubre un par de lenguas de muy bajos recursos (el wallisiano es una lengua polinesia hablada en Wallis y Futuna) para el que existen pocas alternativas abiertas. El repositorio es pequeño (0,3 GB) y se distribuye únicamente en safetensors, listo para cargar con `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parámetros totales | 63.507.837 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en el repositorio; la model card menciona builds CTranslate2 INT8 fuera de este repo |
| Idiomas soportados | wallisiano (`wls`) como origen, inglés (`en`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, heredada íntegramente de `Helsinki-NLP/opus-mt-wls-en`. No se introducen cambios estructurales: el trabajo de WindyTranslate consiste en un fine-tune LoRA (método denominado `windy-hallmark`) entrenado sobre datos de corpus paralelo y posteriormente fusionado en los pesos base.

La model card indica que 36 de los 254 tensores del modelo fueron modificados, con un delta máximo absoluto de 7.200e-05. Esta magnitud es muy pequeña, lo que sugiere un ajuste conservador que preserva casi por completo el comportamiento del modelo original. No se especifica el número de tokens de entrenamiento, la composición del dataset paralelo ni si se aplicaron técnicas de RLHF o DPO; ninguno de esos datos está disponible.

## Capacidades

- Traducción automática unidireccional de wallisiano a inglés.
- Generación de texto seq2seq mediante `AutoModelForSeq2SeqLM` de `transformers`.
- Procesamiento por lotes (`batch_decode`) con padding.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada estrictamente al par `wls` → `en`.

## Casos de uso

- Traducción de documentación administrativa en wallisiano: el modelo permite convertir textos oficiales, actas o comunicados escritos en wallisiano a inglés para su difusión o archivo, aprovechando que el par de lenguas apenas tiene alternativas abiertas.
- Digitalización y preservación lingüística: investigadores que trabajan con corpus en wallisiano pueden traducir automáticamente colecciones de textos históricos o etnográficos al inglés para facilitar su análisis comparativo.
- Localización de contenido web comunitario: sitios de organizaciones de Wallis y Futuna pueden traducir sus páginas al inglés con un modelo de 0,3 GB desplegable en hardware modesto.
- Subtitulado y traducción de material audiovisual: transcripciones en wallisiano pueden pasarse por el modelo para generar subtítulos en inglés en flujos de postproducción.
- Apoyo a traductores humanos: el modelo sirve como borrador inicial que un traductor revisa, reduciendo el tiempo de primera pasada en un par de lenguas sin herramientas comerciales.
- Investigación en traducción de lenguas de bajos recursos: el modelo es un punto de partida reproducible (licencia Apache 2.0) para experimentos de fine-tuning o evaluación en pares polinesios.
- Integración en pipelines de datos: al cargarse con `transformers` y admitir procesamiento por lotes, puede insertarse en scripts de preprocesamiento que normalicen corpus multilingües antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica explícitamente que el modelo "no ha sido puntuado todavía" y que la verificación tensor a tensor solo acredita la procedencia de los pesos, no la calidad de la traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 250 MB para los pesos (63,5 M de parámetros), más overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: alrededor de 130 MB de pesos.
- GPU recomendadas: cualquier GPU consumer sirve (GTX 1050, RTX 2060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en placas integradas con suficiente memoria.
- Opciones de despliegue: `transformers` (soporte nativo), endpoints de Hugging Face; la model card menciona builds CTranslate2 INT8 fuera de este repositorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Dirección | Licencia | Notas |
|---|---|---|---|---|
| WindyTranslate/translate-wls-en | 63,5 M | wls → en | Apache 2.0 | Fine-tune LoRA fusionado sobre el base; sin benchmarks |
| Helsinki-NLP/opus-mt-wls-en | 63,5 M | wls → en | Apache 2.0 | Modelo base original del que deriva; sin benchmarks publicados en esta ficha |
| Otros modelos OPUS-MT para lenguas polinesias | no disponible | varios | Apache 2.0 (según familia) | No se dispone de datos concretos en la información proporcionada |

No se dispone de información sobre modelos comparables adicionales para el par wallisiano-inglés en la documentación consultada.

## Limitaciones y advertencias

- Dirección única: solo traduce de `wls` a `en`; no soporta la dirección inversa.
- Sin evaluación de calidad: no existe ningún benchmark ejecutado sobre este modelo, por lo que no hay evidencia publicada de que mejore al base `Helsinki-NLP/opus-mt-wls-en`.
- El delta máximo de pesos es de 7.200e-05, muy pequeño; el efecto real del fine-tune sobre la calidad es incierto.
- La model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Riesgo de alucinación en traducción: como todo modelo seq2seq, puede omitir, duplicar o inventar contenido, especialmente en entradas largas o fuera de dominio.
- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Longitud de contexto: no disponible; los modelos Marian suelen tener límites de secuencia cortos, pero no se especifica en la documentación.
- Uso comercial: permitido bajo Apache 2.0, con la obligación de mantener la atribución a Helsinki-NLP y el aviso de licencia.
- El repositorio no incluye builds cuantizados (CTranslate2 INT8 u otros), que deben obtenerse por separado.
- El modelo tiene 7 descargas y 0 likes en el Hub, lo que indica una adopción prácticamente nula y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-wls-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-wls-en
- Ficha del catálogo del autor: https://windytranslate.com/models/translate-wls-en
- Aplicación web del autor: https://windytraveler.com
