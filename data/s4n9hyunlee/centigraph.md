# s4n9hyunlee/CentiGraph

## Resumen

CentiGraph (CEll-ceNTrIc GRAPH) es un modelo de representacion auto-supervisada para proteomica espacial desarrollado por Sanghyun Lee, Seungho Han y Kwangsoo Kim, con apoyo del programa de utilizacion de GPU de NIPA (Corea). Su objetivo es convertir cada celula segmentada de una seccion de imagen multiplexada (CODEX, CellDIVE, IBEX, MxIF, CyCIF, IMC) en un vector denso de 256 dimensiones que integra las intensidades de sus marcadores, una embedding de imagen CNN y el contexto tisular de sus vecinos.

El modelo combina un Graph Transformer de 8 capas (ancho 512, 8 cabezas) sobre un grafo espacial k-NN con dos vistas (global de 4 saltos, hasta 134 celulas; local de 1 salto, hasta 9 celulas) y un esquema de auto-supervision tipo DINO con 64 prototipos, reconstruccion de marcadores y un termino de entropia de uso de prototipos. Se entreno durante 250 epocas (311.312 pasos, batch global 2.048) sobre 204.021.172 celulas procedentes de 598 muestras publicas, empleando 4 GPU H200 con DDP durante 18 horas.

Su relevancia actual radica en que ofrece una alternativa auto-supervisada a los metodos de fenotipado celular supervisados o basados en marcadores medidos, con mejoras reportadas frente a KRONOS en conservacion biologica (+36,4%) y solapamiento de vecinos espaciales (+48,5%) en los 9 cohortes de test de spora-bench (182.842 celulas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Transformer de 8 capas, ancho 512, 8 cabezas; doble vista espacial k-NN (global 4 saltos, local 1 salto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (grafo de hasta 134 celulas en vista global y 9 en vista local) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de representacion sobre datos de imagenes multiplexadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `centigraph_e250.pt`, `image_encoder.pt`), mas `config.json` y `vocab.tsv` |
| Dimension de embedding | 256 |
| Vocabulario de marcadores | 199 marcadores (los ausentes se enmascaran) |
| Entrada por celula | medias de marcadores, geometria celular y features CNN (crop de 64 px y tile de 256 px) |
| Encoder de imagen | SimCLR ResNet-18, 199 canales de entrada, salida de 256 dimensiones |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

CentiGraph es un Graph Transformer que opera sobre un grafo espacial k-NN construido a partir de las coordenadas de las celulas segmentadas. Cada nodo (celula) se representa mediante la combinacion de tres fuentes: las medias de intensidad de sus marcadores sobre un vocabulario de 199 nombres canonicos (con mascara para marcadores ausentes), su geometria celular y una embedding CNN de 256 dimensiones extraida por un SimCLR ResNet-18 de 199 canales entrenado sobre un crop de 64 px de la celula y un tile de 256 px a su alrededor. El grafo se presenta en dos vistas: una vista global de 4 saltos con k = 8 y hasta 134 celulas, y una vista local de 1 salto con hasta 9 celulas.

El entrenamiento es auto-supervisado y combina tres senales: destilacion de contexto DINO con 64 prototipos (el profesor es una media movil exponencial del estudiante, con coeficiente 0,996 que asciende hasta 1), reconstruccion de marcadores y un termino de entropia que fomenta el uso equilibrado de prototipos. Se ejecutaron 250 epocas (311.312 pasos, batch global 2.048) sobre 204.021.172 celulas de 598 muestras publicas: releases NIH-NIAID CellDIVE, IBEX y MxIF, CODEX de bazo y timo de la Universidad de Florida, y 7 cohortes de la coleccion spora (ruf2023tumor, lin2023multiplexed, hoefflin2026spatial, hickey2023organization, haist2026lymph, monkman2024spatial, lin2023high). El hardware fueron 4 H200 con DDP durante 18 horas, con una utilizacion media de GPU del 93,9%.

## Capacidades

- Generacion de embeddings de 256 dimensiones por celula a partir de imagenes multiplexadas de proteomica espacial.
- Integracion multimodal de tres fuentes por celula: intensidades de marcadores, geometria y features CNN de imagen.
- Modelado de contexto tisular mediante grafo espacial k-NN con doble vista (global y local).
- Auto-supervision con DINO, reconstruccion de marcadores y regularizacion de uso de prototipos.
- Extraccion de representaciones para tareas posteriores de fenotipado celular, clustering, correccion de batch y analisis de vecindad espacial.
- Soporte de mascaras para marcadores ausentes fuera del vocabulario de 199 marcadores.
- No es un modelo generativo de texto ni soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Fenotipado celular no supervisado en cohortes de proteomica espacial: el modelo genera embeddings de 256 dimensiones por celula que pueden agruparse con metodos como Leiden o k-means para descubrir tipos celulares sin etiquetas, aprovechando que el entrenamiento DINO produce prototipos discriminativos.
- Correccion de batch entre pacientes o estudios: los embeddings integran contexto espacial y marcadores, y el benchmark reporta una puntuacion de correccion de batch de 0,544 (batch ASW, iLISI, kBET) frente a 0,527 de KRONOS, lo que lo hace adecuado para armonizar cohortes antes de analisis comparativos.
- Analisis de microambiente tumoral: la vista global de 4 saltos con hasta 134 celulas captura el vecindario de cada celula, permitiendo estudiar interacciones celula-celula y patrones de infiltracion en secciones CODEX o CyCIF.
- Construccion de grafos celulares para modelos posteriores: los embeddings y el grafo k-NN pueden alimentar clasificadores de tipo celular, modelos de supervivencia o analisis de nichos espaciales en pipelines de investigacion traslacional.
- Recuperacion de vecinos espaciales y analisis de nichos: el modelo reporta un solapamiento de vecinos espaciales @8 de 0,094 frente a 0,063 de KRONOS (+48,5%), util para identificar nichos celulares recurrentes en tejido.
- Integracion en pipelines de imagen multiplexada (CODEX, CellDIVE, IBEX, MxIF, CyCIF, IMC): la CLI `python -m centigraph.evaluate embed DATASET_DIR out.npz` permite generar embeddings por campo de vision a partir de `cells.npz`, `meta.json` y `cells.parquet`.
- Pretratamiento para modelos de referencia: los embeddings pueden compararse con firmas de marcadores medidas (scGraph de 0,811 frente a 0,798 de KRONOS) para validar la calidad de la representacion antes de entrenar modelos supervisados.

## Benchmarks y rendimiento

Evaluacion sobre los 9 cohortes de test de spora-bench (182.842 celulas, ninguna usada en preentrenamiento). Valores medios sobre los 9 cohortes; mayor es mejor. KRONOS se extrajo con la integracion de spora-bench, copiando el tile celular antes de la imputacion de fondo.

| Metrica | CentiGraph | KRONOS | Diferencia |
|---|---|---|---|
| Conservacion biologica (ARI, NMI, cell-type ASW) | 0,459 | 0,336 | +36,4% |
| Correccion de batch (batch ASW, iLISI, kBET; batch = paciente) | 0,544 | 0,527 | +3,3% |
| scGraph (referencia: marcadores medidos) | 0,811 | 0,798 | +1,7% |
| Solapamiento de vecinos espaciales @8 | 0,094 | 0,063 | +48,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,2 GB y el backbone es un Graph Transformer de 8 capas con ancho 512, por lo que la inferencia es ligera en comparacion con modelos de lenguaje.
- GPU recomendadas: el entrenamiento se realizo con 4 H200 con DDP (18 h, 93,9% de utilizacion media); para inferencia se indica `--device cuda:0`, sin especificar modelo de GPU.
- Cabe en GPU consumer: no disponible de forma explicita, aunque el tamano del modelo y del repositorio sugiere que si; no se proporcionan cifras de VRAM.
- Opciones de despliegue: paquete Python `centigraph` (`pip install -e .`) con la CLI `python -m centigraph.evaluate embed`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / vista | Conservacion biologica | Correccion de batch | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| CentiGraph | Graph Transformer auto-supervisado (DINO) | no disponible | Grafo k-NN, hasta 134 celulas (global) y 9 (local) | 0,459 | 0,544 | Apache 2.0 | Hugging Face + GitHub |
| KRONOS | Modelo de referencia para proteomica espacial | no disponible | no disponible | 0,336 | 0,527 | no disponible | Integrado en spora-bench |
| Marcadores medidos (referencia scGraph) | Baseline sin modelo | no aplica | no aplica | mayor en 3 de 9 cohortes | no disponible | no aplica | no aplica |

## Limitaciones y advertencias

- La conservacion de tipos celulares no siempre supera a los marcadores medidos: los marcadores obtienen una puntuacion biologica mayor en 3 de los 9 cohortes de spora-bench y un scGraph superior de media.
- Los marcadores fuera del vocabulario de 199 nombres canonicos se ignoran, lo que puede degradar la representacion en paneles con marcadores no incluidos.
- El modelo se entreno solo con datos publicos de imagen multiplexada y no se ha validado en cohortes privadas ni en plataformas no representadas en el corpus.
- Los resultados de benchmark son medias sobre 9 cohortes; el rendimiento por cohorte individual puede variar y no se detalla en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento provienen de releases publicos cuyos terminos deben respetarse y citarse.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues; cualquier uso fuera de representacion celular en proteomica espacial no esta cubierto.
- Riesgo de alucinacion no aplica en el sentido habitual, pero los embeddings pueden reflejar sesgos de los datasets de entrenamiento (composicion de tejidos, plataformas y pacientes).

## Enlaces

- Hugging Face: https://huggingface.co/s4n9hyunlee/CentiGraph
- Repositorio GitHub: https://github.com/s4n9hyun/CentiGraph
- Preprint bioRxiv: https://doi.org/10.64898/2026.12.10.773108
- Preprint (URL directa): https://www.biorxiv.org/content/10.64898/2026.12.10.773108v1
- Zenodo (resultados, barrido de hiperparametros, manifiesto del corpus y scripts de figuras, CC BY 4.0): https://doi.org/10.5281/zenodo.25217312
