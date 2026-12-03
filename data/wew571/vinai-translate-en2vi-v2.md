# wew571/vinai-translate-en2vi-v2

## Resumen

VinAI Translate en→vi v2 es un modelo de traducción automática neuronal (NMT) para la dirección inglés-vietnamita, desarrollado originalmente por VinAI Research y publicado como `vinai/vinai-translate-en2vi-v2`. Esta ficha corresponde a una conversión comunitaria realizada por el usuario `wew571` al formato CTranslate2 con pesos en float16, sin reentrenamiento ni ajuste fino adicional. El objetivo de esta conversión es permitir una inferencia eficiente en CPU y GPU dentro del ecosistema CTranslate2, que es el que utiliza la aplicación Live Trans durante su proceso de instalación.

El modelo subyacente es un transformer encoder-decoder de tipo mBART, adaptado específicamente para el par inglés-vietnamita. La conversión mantiene el tokenizer SentencePiece original y añade los tokens de idioma propios de mBART (`en_XX` como origen y `vi_VN` como prefijo de destino). El repositorio ocupa 2,5 GB e incluye únicamente los artefactos necesarios para CTranslate2: `model.bin`, `config.json`, `shared_vocabulary.json` y el modelo SentencePiece.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar traducción inglés-vietnamita de calidad con latencia baja y sin dependencia de PyTorch/Transformers en tiempo de inferencia. No obstante, conviene tener presente que se trata de una conversión de formato, no de un modelo nuevo, y que la licencia AGPL-3.0 impone obligaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (CTranslate2); el repositorio no incluye otras variantes |
| Idiomas soportados | inglés (en), vietnamita (vi) |
| Licencia | AGPL-3.0 |
| Formato de pesos | CTranslate2 (`model.bin`), tokenizer SentencePiece (`sentencepiece.bpe.model`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia mBART, tal y como indican las etiquetas del repositorio. La conversión a CTranslate2 conserva la arquitectura y los pesos originales, únicamente cambia el formato de serialización y reduce la precisión a float16. No se ha realizado ajuste fino ni modificación de los pesos durante la conversión, según declara el autor. El tokenizer SentencePiece se copia sin cambios desde el repositorio upstream.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El paper asociado (Nguyen et al., INTERSPEECH 2022) describe el sistema VinAI Translate, pero esta ficha no incluye sus cifras concretas de entrenamiento. La innovación técnica destacable de esta conversión es el soporte de inferencia eficiente vía CTranslate2, con posibilidad de ejecución en CPU o CUDA, y el uso de prefijos de idioma (`en_XX` en origen, `vi_VN` en destino) característico de mBART.

## Capacidades

- Traducción de texto inglés a vietnamita, dirección única (en→vi).
- Generación de traducciones con control de idioma de destino mediante prefijo `vi_VN`.
- Tokenización SentencePiece compatible con el modelo original.
- Inferencia en CPU y GPU mediante CTranslate2 (`device="cpu"` o `device="cuda"`).
- Integración con `huggingface_hub` para descarga y verificación de checksums.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- No soporta visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al par en→vi.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías de inglés a vietnamita en pipelines por lotes usando `translate_batch`, con la ventaja de que CTranslate2 permite procesar varios segmentos simultáneamente en CPU.
- Localización de interfaces de usuario: adecuado para traducir cadenas cortas de aplicaciones (menús, mensajes de error) donde la latencia baja de CTranslate2 en CPU resulta suficiente para generar traducciones bajo demanda.
- Subtitulado y transcripción en vivo: es el caso de uso declarado por Live Trans, que descarga este modelo durante su instalación para traducir transcripciones de inglés a vietnamita en tiempo real.
- Atención al cliente en vietnamita: se puede integrar en un backend que reciba consultas en inglés y las traduzca a vietnamita antes de pasarlas a un sistema de respuestas, aprovechando la inferencia ligera en CPU.
- Preprocesado para búsqueda o análisis: traducción de corpus en inglés a vietnamita para alimentar índices de búsqueda o análisis de sentimiento en vietnamita.
- Traducción por lotes en servidores sin GPU: al soportar `device="cpu"`, el modelo puede desplegarse en entornos sin acelerador hardware, lo que reduce costes de infraestructura para volúmenes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 2,5 GB en float16, por lo que se requiere al menos esa cantidad de memoria (o RAM si se ejecuta en CPU).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM libre para cargar los pesos en float16; no se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: CTranslate2 (CPU o CUDA), con tokenizer SentencePiece y descarga vía `huggingface_hub`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| wew571/vinai-translate-en2vi-v2 (esta ficha) | no disponible | no disponible | AGPL-3.0 | CTranslate2 float16 | Hugging Face |
| vinai/vinai-translate-en2vi-v2 (upstream) | no disponible | no disponible | AGPL-3.0 | PyTorch/Transformers | Hugging Face |
| Otros modelos de traducción en→vi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce de inglés a vietnamita; no soporta vi→en.
- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado con datos no especificados, pueden existir sesgos lingüísticos y culturales no declarados.
- Riesgo de alucinación: como todo modelo generativo de traducción, puede producir traducciones plausibles pero incorrectas, especialmente en textos técnicos o ambiguos.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información disponible.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft fuerte; el uso comercial o la integración en servicios en red puede requerir la liberación del código fuente bajo la misma licencia.
- Es una conversión de formato, no un modelo nuevo: los pesos no se han reentrenado, por lo que hereda las limitaciones del modelo upstream.
- No incluye los archivos PyTorch/Transformers originales; para esos hay que acudir al repositorio upstream.
- Verificación de integridad: el autor indica que Live Trans fija un commit concreto y verifica checksums, pero el repositorio en sí no garantiza esa verificación para otros usuarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wew571/vinai-translate-en2vi-v2
- Modelo upstream: https://huggingface.co/vinai/vinai-translate-en2vi-v2
- Revisión upstream referenciada: https://huggingface.co/vinai/vinai-translate-en2vi-v2/tree/82f8c91bd22e82085186b45a8a76373f5a79f667
- Paper (OpenReview): https://openreview.net/forum?id=CRg-RaxKnai
- Repositorio VinAI Translate: https://github.com/VinAIResearch/VinAI_Translate
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Live Trans: https://github.com/wew571/Live-Trans
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
