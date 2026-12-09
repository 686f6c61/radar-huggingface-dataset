# tiefiguetuo/NLLB_20_finetuned

## Resumen

NLLB_20_finetuned es un ajuste fino del modelo Facebook/nllb-200-distilled-600M orientado a la traduccion automatica neuronal del dyula (diula) al frances. Lo desarrollan TUO Tiefigue Adiarra, Ismael KONE y Monsia DOUGban en el marco de un trabajo academico sobre procesamiento de lenguas africanas de bajos recursos. El modelo parte de la arquitectura m2m_100 (transformer encoder-decoder) que emplea NLLB y cuenta con 615.073.792 parametros totales, coherente con la version destilada de 600M de NLLB.

El problema que aborda es la escasez de herramientas de traduccion para el dyula, una lengua mande hablada en Costa de Marfil y Burkina Faso. El autor reporta un corpus paralelo de 10.929 frases dyula-frances recogidas en ambos paises, sobre el que se realizo el ajuste fino durante 20 epocas. El resultado reportado es un BLEU de 11,57, una cifra baja pero que el autor presenta como prometedora dada la limitacion de recursos linguisticos disponibles.

Es relevante ahora por dos motivos: por un lado, ilustra el patron habitual de adaptacion de modelos multilingues grandes a lenguas de bajos recursos mediante fine-tuning supervisado; por otro, su licencia OSL-3.0 y su reducido tamano lo hacen desplegable en hardware modesto, lo que facilita su uso en contextos con infraestructura limitada. El repositorio es pequeno (2,5 GB), tiene 18 descargas y ningun "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (m2m_100, base de NLLB-200) |
| Parametros totales | 615.073.792 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (NLLB-200 usa secuencias de hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar de transformers (int8, fp16, bf16) |
| Idiomas soportados | Dyula y frances (par de traduccion declarado: dyula-frances) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Facebook/nllb-200-distilled-600M, un transformer encoder-decoder de tipo m2m_100 con 615 millones de parametros. NLLB-200 fue disenado por Meta AI (2022) para cubrir 200 lenguas, incluidas muchas de bajos recursos, y la variante destilada reduce el coste computacional manteniendo parte de la cobertura linguistica. El ajuste fino se realizo sobre el par dyula-frances, por lo que el modelo hereda la tokenizacion y el esquema de identificadores de lengua de NLLB.

El entrenamiento se ejecuto en Lightning AI con una GPU A100, durante 20 epocas, con batch size de 16 y learning rate de 2e-5. El corpus se dividio en 8.065 frases de entrenamiento (aproximadamente el 74 %), 1.471 de validacion (13 %) y 1.393 de prueba (13 %), sobre un total de 10.929 pares de frases recogidos en Costa de Marfil y Burkina Faso. La model card no detalla la composicion exacta del dataset, ni si hubo tecnicas de augmentation, filtrado o decodificacion especulativa. Tampoco se especifica si se aplico RLHF o DPO, algo poco habitual en tareas de traduccion. El autor menciona ademas un estudio comparativo con mBART y el uso del corpus bambara-frances bayelemabaga (2025) para evaluar la transferibilidad entre lenguas mande proximas.

## Capacidades

- Traduccion automatica de dyula a frances en modalidad texto a texto.
- Traduccion bidireccional potencial (frances a dyula) gracias a la herencia de NLLB, aunque la model card solo documenta el sentido dyula-frances.
- Generacion de texto condicionada a la tarea de traduccion (pipeline text2text-generation).
- Manejo de vocabulario y estructuras propias de una lengua mande de bajos recursos, con corpus recolectado en contextos reales de uso.
- Compatibilidad con el ecosistema transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo thinking ni capacidades multimodales.

## Casos de uso

- Traduccion de documentacion administrativa y sanitaria: el modelo puede traducir folletos, formularios y avisos del frances al dyula para comunidades de Costa de Marfil y Burkina Faso, aprovechando que fue entrenado con frases de uso real en ambos paises.
- Localizacion de interfaces y contenidos digitales: integracion en pipelines de i18n para generar versiones en dyula de menus, notificaciones y textos de aplicaciones moviles, con revision humana posterior dado el BLEU limitado.
- Apoyo a la ensenanza y preservacion linguistica: generacion de glosas y traducciones de referencia para materiales educativos bilingues, util en escuelas rurales donde el dyula es lengua vehicular.
- Investigacion en lenguas de bajos recursos: uso como linea base reproducible para experimentos de fine-tuning, comparacion con mBART o evaluacion de tecnicas de transferencia entre lenguas mande como el bambara.
- Traduccion de contenido periodistico y comunitario: procesamiento por lotes de noticias locales o comunicados de ONG para difusion en dyula, con un coste computacional bajo al tratarse de un modelo de 615M de parametros.
- Prototipado de asistentes conversacionales multilingues: incorporacion del modelo como modulo de traduccion en un sistema mayor que atienda consultas en dyula y responda en frances, por ejemplo en atencion ciudadana o telefonia basica.
- Generacion de corpus paralelos sinteticos: traduccion masiva de textos franceses para ampliar datasets de entrenamiento de otros modelos, filtrando despues por calidad con metricas como ChrF o ROUGE.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| BLEU | 11,57 |
| ChrF | No disponible como valor numerico en la model card (solo se menciona como metrica empleada) |
| ROUGE | No disponible como valor numerico en la model card (solo se menciona como metrica empleada) |

No se han publicado en la informacion disponible resultados comparativos numericos frente a mBART ni frente a otros modelos, mas alla de la mencion a un estudio comparativo sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,3-1,5 GB para los pesos (615M de parametros), mas overhead de activaciones y cache; en la practica cabe en GPUs con 4 GB o mas.
- VRAM estimada en int8: aproximadamente 0,7-0,9 GB para los pesos, viable en GPUs de 2-4 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala (el autor uso una A100); para inferencia basta una T4, L4, RTX 3060, RTX 4060 o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline text2text-generation), endpoints compatibles, y exportacion a otros runtimes si se convierte el modelo; no se documenta soporte nativo de GGUF, vLLM, TGI o llama.cpp en la model card.
- Latencia y throughput: no disponibles. Por tamano, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiefiguetuo/NLLB_20_finetuned | 615M | No disponible | Dyula-frances | OSL-3.0 | Hugging Face, 18 descargas |
| Facebook/nllb-200-distilled-600M | 615M | 512 tokens (referencia NLLB) | 200 lenguas | CC-BY-NC-4.0 | Hugging Face, ampliamente usado |
| Facebook/mbart-large-50 | 610M | 1024 tokens (referencia mBART) | 50 lenguas | MIT | Hugging Face |
| Facebook/nllb-200-1.3B | 1,3B | 512 tokens (referencia NLLB) | 200 lenguas | CC-BY-NC-4.0 | Hugging Face |

La comparativa se limita a parametros, cobertura y licencia: no hay cifras de BLEU publicadas en la informacion disponible para situar este ajuste frente a las alternativas en el par dyula-frances.

## Limitaciones y advertencias

- Calidad de traduccion limitada: el BLEU de 11,57 es bajo en terminos absolutos, lo que implica errores frecuentes de fluidez y fidelidad; no es apto para produccion sin revision humana.
- Corpus de entrenamiento pequeno (8.065 frases) y recolectado en dos paises, lo que puede introducir sesgos dialectales y de dominio (probablemente textos comunitarios o religiosos).
- Riesgo de alucinacion y de traducciones inventadas en segmentos fuera de dominio o con vocabulario tecnico no visto durante el entrenamiento.
- Cobertura linguistica restringida al par dyula-frances; el comportamiento en otras lenguas, aunque herede los identificadores de NLLB, no esta validado y puede degradarse.
- La model card declara el tag de idioma "fr" unicamente, mientras que el texto describe el par dyula-frances; la metadata de idiomas es incompleta y puede afectar al filtrado automatico en pipelines.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de redistribucion del codigo bajo la misma licencia en caso de modificacion y distribucion; conviene revisar la compatibilidad con el producto antes de integrarlo.
- El modelo base NLLB-200-distilled-600M tiene licencia CC-BY-NC-4.0, lo que plantea dudas sobre la relicenciacion a OSL-3.0 del ajuste fino; es un punto a verificar legalmente antes de un uso comercial.
- No hay informacion sobre sesgos demograficos, de genero o geograficos evaluados, ni sobre mitigaciones aplicadas.
- Sin datos de benchmarks comparativos ni de latencia, lo que dificulta estimar el coste real en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiefiguetuo/NLLB_20_finetuned
- Modelo base NLLB-200-distilled-600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- Paper NLLB-200 (No Language Left Behind, Meta AI, 2022): https://arxiv.org/abs/2207.04672
- Repositorio NLLB en GitHub: https://github.com/facebookresearch/fairseq/tree/nllb
- Modelo mBART-large-50 (referencia comparativa): https://huggingface.co/facebook/mbart-large-50
- Corpus bayelemabaga (bambara-frances, 2025): no disponible como enlace verificado en la informacion proporcionada
