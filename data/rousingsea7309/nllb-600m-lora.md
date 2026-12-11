# RousingSea7309/nllb-600M-lora

## Resumen

nllb-600M-lora es un adaptador LoRA publicado por RousingSea7309 sobre el modelo de traduccion automatica facebook/nllb-200-distilled-600M. El adaptador especializa el modelo base para traduccion a nivel de frase entre ingles (en), frances (fr), arabe (ar) y suajili (sw), cubriendo las seis direcciones que conectan cada uno de esos idiomas con el ingles (en-fr, fr-en, en-ar, ar-en, en-sw, sw-en). El modelo base es un transformer encoder-decoder seq2seq de 600 millones de parametros derivado de la familia NLLB-200 de Meta.

El interes de esta publicacion es acotado: se trata de un ajuste fino de bajo rango (r=8, alpha=64) aplicado sobre proyecciones de atencion y capas feed-forward, con un conjunto de datos mixto de hasta 20.000 pares por direccion procedente de OPUS-100, News Commentary y corpus de suajili (MAFAND-MT, entre otros). El resultado es un adaptador ligero (repo de 0,3 GB) que se fusiona con el modelo base para producir un unico modelo de traduccion.

La relevancia practica es limitada por su naturaleza experimental: no hay resultados de evaluacion publicados en el repositorio en el momento de redactar esta ficha, la licencia no esta declarada y parte de los datos de entrenamiento son no comerciales. Resulta util como ejemplo reproducible de ajuste LoRA para traduccion multilingue de bajo coste, no como sustituto de un sistema de traduccion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) con adaptador LoRA sobre el modelo base NLLB-200 distilled |
| Parametros totales | 600 M en el modelo base; el adaptador LoRA anade un numero no especificado de parametros entrenables (r=8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base NLLB-200 usa segmentos de hasta 512 tokens; el autor no lo declara) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | en, fr, ar, sw (direcciones en-fr, fr-en, en-ar, ar-en, en-sw, sw-en) |
| Licencia | no disponible (la model card advierte que las licencias de los datos de entrenamiento difieren y no se verificaron; MAFAND-MT es CC BY-NC 4.0) |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `best_model`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre facebook/nllb-200-distilled-600M, un transformer encoder-decoder con tokenizador SentencePiece y tokens de idioma NLLB (eng_Latn, fra_Latn, arb_Arab, swh_Latn) que se fuerzan como token BOS del decodificador. El ajuste emplea LoRA con r=8, alpha=64 y dropout de 0,05 sobre las proyecciones q_proj, k_proj, v_proj, out_proj, fc1 y fc2. Los hiperparametros reportados son learning rate 2,57e-4 y warmup ratio 0,0185.

Los datos de entrenamiento combinan hasta 20.000 pares por direccion (ambas direcciones de cada par idiomatico) procedentes de OPUS-100, News Commentary, MAFAND-MT (suajili), nllb-en-sw-20K (limitado a 6.000 filas) y en-sw-processed (limitado a 6.000 filas). El pipeline de limpieza incluye filtros de longitud en tokens y de ratio de longitud, filtros de marcado, identificacion de idioma con fastText, deduplicacion y eliminacion de pares que contuvieran frases del conjunto de test. La perdida de validacion final reportada es 1,2304, que el propio autor califica de proxy y no de medida de calidad de traduccion.

## Capacidades

- Traduccion de texto a nivel de frase en seis direcciones: en-fr, fr-en, en-ar, ar-en, en-sw y sw-en.
- Generacion con decodificacion por haz (num_beams=4 en el ejemplo de uso) y control explicito del idioma destino mediante forced_bos_token_id.
- Uso como adaptador PEFT fusionable (`merge_and_unload`) para obtener un modelo unico sin sobrecarga en inferencia.
- No soporta tool calling ni function calling.
- No esta orientado a razonamiento multi-paso ni a uso como agente.
- No dispone de modo thinking ni de capacidades de vision o audio.
- Cobertura multilingue limitada estrictamente a los cuatro idiomas entrenados; el modelo base cubre mas idiomas en zero-shot, pero el adaptador no los ha visto.

## Casos de uso

- Traduccion de titulares y frases sueltas en ingles, frances, arabe y suajili: el modelo esta entrenado a nivel de frase, por lo que encaja en pipelines que segmentan primero el texto y traducen unidad a unidad.
- Prototipado rapido de un servicio de traduccion bilingue: al ser un adaptador de 0,3 GB sobre un modelo de 600 M, se puede desplegar en una sola GPU consumer para pruebas internas.
- Generacion de subtitulos o transcripciones traducidas: la entrada por frases cortas y la decodificacion por haz permiten procesar lineas de subtitulo de forma independiente.
- Localizacion de contenido periodistico en suajili: parte de los datos de entrenamiento provienen de News Commentary y MAFAND-MT (dominio noticias), lo que alinea el modelo con ese registro.
- Investigacion sobre ajuste LoRA en traduccion: sirve como referencia reproducible de hiperparametros (r=8, alpha=64, lr 2,57e-4) y de pipeline de limpieza de corpus para experimentos academicos.
- Base para un ajuste posterior en un dominio especifico: el adaptador se puede fusionar con NLLB-200 distilled y reentrenar sobre datos propios de un vertical concreto (legal, medico) partiendo de una especializacion ya existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion chrF++ por direccion frente al modelo base zero-shot se publicara en la carpeta `results/` del repositorio, pero no se proporcionan cifras. La perdida de validacion (1,2304) no constituye una medida de calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 600 M en fp16 requiere aproximadamente 1,2-1,5 GB de VRAM; en int8 baja a unos 0,7-1 GB, y en 4 bits a menos de 0,5 GB. El adaptador LoRA anade una sobrecarga minima (repo de 0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para lotes grandes conviene una GPU con 8 GB o mas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM y TGI para servir el modelo fusionado, y llama.cpp/Ollama solo si se convierte previamente a GGUF (no hay conversion publicada).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 600 M con decodificacion por haz de 4, la latencia por frase sera del orden de decenas de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nllb-600M-lora (este) | 600 M + LoRA | no disponible | en, fr, ar, sw | no disponible | Hugging Face, 0 descargas |
| facebook/nllb-200-distilled-600M | 600 M | 512 tokens (aprox.) | 200 idiomas | CC BY-NC 4.0 | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-en-fr (y variantes) | ~77 M por par | 512 tokens (aprox.) | un par por modelo | CC BY 4.0 (segun variante) | Hugging Face |
| facebook/m2m100_418M | 418 M | 1024 tokens (aprox.) | 100 idiomas | MIT | Hugging Face |

La comparacion con el modelo base es la mas directa: este adaptador restringe el soporte a cuatro idiomas y seis direcciones a cambio de una especializacion que no esta cuantificada con metricas publicas. Frente a los modelos OPUS-MT por par, ofrece un unico checkpoint multilingue pero con menor ligereza por direccion. Frente a m2m100_418M, la licencia del adaptador es incierta, lo que es un inconveniente relevante para uso comercial.

## Limitaciones y advertencias

- Modelo a nivel de frase: es necesario segmentar articulos o parrafos en frases antes de traducir; no esta disenado para documentos largos.
- El arabe produce salidas aproximadamente 1,8 veces mas largas en tokens que el ingles, por lo que conviene mantener las frases origen cortas al traducir hacia arabe.
- Los datos de suajili mezclan noticias y texto general, con calidad y dominio variables.
- No hay evaluacion humana ni resultados chrF++ publicados; la perdida de validacion no es un indicador fiable de calidad.
- La licencia del adaptador no esta declarada y las licencias de los datos de entrenamiento no se verificaron; MAFAND-MT es CC BY-NC 4.0 (no comercial), lo que impide asumir uso comercial sin revisar cada fuente.
- Riesgo de alucinacion y de traducciones incorrectas en dominios alejados de los datos de entrenamiento (noticias y texto general).
- Cobertura limitada a cuatro idiomas y seis direcciones; no se ha entrenado para otras combinaciones aunque el modelo base las soporte en zero-shot.
- El repositorio registra 0 descargas y 1 like, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RousingSea7309/nllb-600M-lora
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset News Commentary: https://huggingface.co/datasets/Helsinki-NLP/news_commentary
- Dataset MAFAND-MT (LAFAND-MT): https://raw.githubusercontent.com/masakhane-io/lafand-mt/main/data/json_files/en-swa/train.json
- Dataset nllb-en-sw-20K: https://huggingface.co/datasets/ArmelRandy/nllb_en_sw_20K
- Dataset en-sw-processed: https://huggingface.co/datasets/amaniopia/en-sw-processed
- Libreria PEFT: https://github.com/huggingface/peft
