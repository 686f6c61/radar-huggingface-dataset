# xeon39/rewan-ckb-en

## Resumen

Rewan (ڕەوان) es un modelo de traduccion automatica de kurdo sorani (kurdo central, `ckb`) a ingles (`en`) desarrollado por el usuario xeon39. Se trata de un fine-tune destilado de MADLAD-400-3B de Google en el que se conserva el encoder original completo y se sustituye el decoder de 32 capas por uno de solo 6 capas, entrenado para reproducir la salida del modelo completo.

El objetivo es reducir el coste computacional de la traduccion sin perder calidad apreciable: segun el autor, traduce aproximadamente tres veces mas rapido en CPU que MADLAD-400-3B con una calidad casi identica, y se distribuye en formato CTranslate2 int8 (1,86 GB frente a 2,95 GB del modelo original). El modelo esta orientado a escenarios de busqueda y traduccion de consultas en tiempo real, como la localizacion de momentos en videos a partir de preguntas en sorani.

Su relevancia radica en que el sorani es un idioma de bajos recursos dentro de los mas de 400 idiomas que cubre MADLAD, y este modelo ofrece una alternativa compacta y ejecutable en CPU para un par de idiomas concreto, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MADLAD-400-3B modificado: encoder completo, decoder reducido a 6 capas) |
| Parametros totales | no disponible (decoder entrenado de 252M pesos; total del modelo base MADLAD-400-3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (una escala por fila) en CTranslate2 |
| Idiomas soportados | kurdo sorani (ckb) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 int8 (1,86 GB) |

## Arquitectura y entrenamiento

El modelo parte de MADLAD-400-3B (Kudugunta et al., 2023) y, concretamente, de la version int8 de Nextcloud-AI (`Nextcloud-AI/madlad400-3b-mt-ct2-int8`). Se congelan el encoder, los embeddings y la capa de salida, y se retienen las capas 1, 7, 13, 20, 26 y 32 del decoder original como inicializacion (252M pesos), descartando las otras 26 capas. El entrenamiento es de destilacion de conocimiento a nivel de secuencia: el decoder reducido se entrena para generar la salida en ingles que produce MADLAD-400-3B con beam 2.

Los datos de entrenamiento son 163.220 frases en sorani con su traduccion generada por MADLAD-400-3B (mas 1.000 frases de validacion). De ellas, 137.373 provienen del texto original en sorani del dataset `HuggingFaceFW/finetranslations` (FineWeb2, ODC-By 1.0), con frases reales de 4 a 20 palabras de la web, seleccionadas la mitad por similitud con preguntas sobre videos y la mitad al azar. Las otras 26.847 son frases en sorani generadas por MADLAD a partir de captions de COCO (CC BY 4.0) y preguntas sobre escenas cotidianas. No se uso la traduccion al ingles propia del dataset finetranslations. El entrenamiento uso AdamW, batch 64, label smoothing 0,05 y 7.000 pasos (3.000 con LR 2e-4 y 4.000 con LR 1,2e-4) en una RTX 5060 Ti durante unos 50 minutos. En las frases de validacion, el modelo predice el 85,9 % de las siguientes palabras del modelo completo, que a su vez predice alrededor del 92 % de las del original.

## Capacidades

- Traduccion de texto en kurdo sorani (ckb) a ingles (en) para frases individuales.
- Traduccion de preguntas cortas y consultas, optimizada para textos de 4 a 20 palabras.
- Generacion de texto en ingles a partir de entrada en sorani.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- Capacidades multilingues limitadas al par ckb-en (el decoder se entreno solo en sorani).
- No dispone de modo vision, audio ni identificacion de etiquetas think.

## Casos de uso

- Busqueda de momentos en videos a partir de preguntas en sorani: se traduce la pregunta al ingles y se usa el texto resultante para buscar en indices de subtitulos o transcripciones. Es el escenario principal para el que se diseno el modelo, con un tiempo medio de traduccion de unos 250 ms en un Intel i5-14400F con 4 hilos.
- Traduccion de consultas en motores de busqueda bilingues: el modelo traduce consultas cortas de 4 a 20 palabras con baja latencia en CPU, adecuado para entornos sin GPU.
- Sistemas de atencion al usuario en kurdo: traduccion de mensajes o tickets al ingles para su procesamiento posterior con modelos mas grandes o flujos internos en ingles.
- Localizacion de subtitulos y transcripciones: traduccion frase a frase de contenido audiovisual en sorani, dividiendo previamente el texto en frases individuales.
- Procesamiento de datos en pipelines de investigacion: normalizacion de corpus en sorani a ingles para analisis de sentimiento, clasificacion o indexacion en un pipeline existente.
- Despliegue en servidores de bajos recursos: al caber en 1,86 GB en formato int8 y ejecutarse en CPU, permite ofrecer traduccion ckb-en en contenedores sin GPU.
- Prototipado de aplicaciones de traduccion en tiempo real: el modelo puede integrarse como microservicio CTranslate2 detras de una API para evaluar calidad antes de invertir en hardware mayor.

## Benchmarks y rendimiento

Resultados sobre localizacion de momentos en videos: 65 preguntas en sorani sobre 20 videos de licencia abierta, buscadas entre 80 videos. MRR mide la posicion del momento correcto en el top 5; R@5 indica si aparece.

| Metrica | MADLAD-400-3B int8 | Rewan | Xêra |
|---|---|---|---|
| MRR | 65,9 | 64,9 | 53,1 |
| R@5 | 78,5 | 75,4 | 64,6 |
| Tiempo de traduccion, mediana (Intel i5-14400F, 4 hilos) | 714 ms | unos 250 ms | 122 ms |

Con 65 preguntas, la diferencia frente al modelo completo es incierta: -0,9 MRR con un intervalo del 95 % entre -5,7 y +3,1.

Calidad por dialectos sobre 300 frases de CORDI (chrF de 0 a 100, mayor es mejor; CORDI se uso solo para pruebas):

| Dialecto | MADLAD-400-3B int8 | Rewan |
|---|---|---|
| Estandar | 41,5 | 40,8 |
| Slemani | 41,3 | 40,2 |
| Hewlêr | 35,3 | 35,6 |
| Mahabad | 41,1 | 40,5 |
| Sine | 33,0 | 33,5 |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo int8 de 1,86 GB requiere aproximadamente 2-3 GB de memoria adicional por los estados intermedios.
- GPU recomendadas: no disponible; el autor lo ejecuta en CPU (Intel i5-14400F, 4 hilos) y lo entreno en una RTX 5060 Ti.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM, y en CPU de escritorio o servidor modesto.
- Despliegue: CTranslate2 (`ctranslate2.Translator` con `device="cpu"` y `compute_type="int8"`), y opciones no probadas en la model card como llama.cpp, Ollama o TGI no estan soportadas de forma nativa por el formato CTranslate2.
- Latencia: unos 250 ms de mediana por pregunta en un Intel i5-14400F con 4 hilos (frente a 714 ms del MADLAD-400-3B int8).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Rewan (xeon39) | MADLAD-400-3B modificado, decoder de 252M | no disponible | chrF 40,8 en estandar, MRR 64,9 | Apache-2.0 | Destilado, int8, 1,86 GB |
| MADLAD-400-3B int8 | 3B | no disponible | chrF 41,5 en estandar, MRR 65,9 | Apache-2.0 | Modelo base, 2,95 GB |
| Xêra (xeon39) | no disponible | no disponible | chrF 53,1 MRR, 64,6 R@5 | no disponible | Hermana mas rapida, 122 ms |

## Limitaciones y advertencias

- Solo traduce de sorani a ingles; pese a que MADLAD-400 cubre mas de 400 idiomas, el decoder de Rewan se entreno unicamente con sorani.
- Repite los errores del modelo completo porque aprendio de ellos, especialmente en nombres poco frecuentes (por ejemplo, "JCPenney" puede convertirse en "JCP Penny").
- Los dialectos hewleri y el sorani de Sine traducen peor que el estandar y el de Slemani, igual que en el modelo completo.
- Entrenado con frases individuales: hay que dividir previamente textos largos en frases.
- El texto de la web contiene sesgos y el modelo puede reproducirlos; ningun revisor humano reviso los pares de entrenamiento.
- Las preguntas vuelven sin signo de interrogacion.
- Es necesario normalizar las letras arabas ي y ك y la grafia antigua de ە a las letras estandar del sorani (ی, ک, ە) antes de traducir, ya que el modelo se entreno con letras estandar.
- Cualquier frase de origen debe ir precedida del token `<2en>`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las fuentes de datos (FineWeb2 ODC-By 1.0, COCO CC BY 4.0) imponen atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xeon39/rewan-ckb-en
- Hermana mas rapida Xêra: https://huggingface.co/xeon39/xera-ckb-en
- Modelo base MADLAD-400-3B: https://huggingface.co/google/madlad400-3b-mt
- Version int8 de Nextcloud-AI: https://huggingface.co/Nextcloud-AI/madlad400-3b-mt-ct2-int8
- Dataset finetranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
- CORDI (dataset de dialectos, Ahmadi et al., LREC-COLING 2024): https://github.com/sinaahmadi/CORDI
