# Viv0605101/anlp-a3-gnn

## Resumen

`Viv0605101/anlp-a3-gnn` no es un modelo de lenguaje generativo, sino una coleccion de checkpoints de PyTorch (`state_dict`) para clasificacion de noticias falsas sobre grafos de difusion de noticias. Los pesos corresponden a la asignacion 3 (parte B) de un curso de NLP avanzado y se entrenaron sobre el conjunto de datos UPFD (User Preference Fake News Detection), concretamente sobre la particion GossipCop. El autor publica cinco semillas por combinacion de arquitectura y tipo de caracteristica, seleccionando en cada caso la epoca con mejor macro-F1 de validacion.

El repositorio incluye seis arquitecturas de redes neuronales sobre grafos: un MLP que solo usa el nodo raiz, GCN, GraphSAGE, GAT, BiGCN (Chen et al., 2021) y una Bi-GCN top-down/bottom-up al estilo de Bian et al. (2020). Ademas se publica un estudio de ablacion de caracteristicas con GraphSAGE usando cuatro representaciones distintas: perfil de usuario, embeddings de spaCy, embeddings de BERT y contenido textual agregado.

Es relevante como referencia reproducible de resultados en deteccion de desinformacion basada en grafos, no como modelo desplegable en produccion. El tamano del repositorio es de 0,1 GB y la licencia es MIT. No hay pipeline de Hugging Face asociado ni informacion sobre idiomas de entrenamiento mas alla del dataset UPFD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales sobre grafos: MLP (solo raiz), GCN, GraphSAGE, GAT, BiGCN, Bi-GCN TD/BU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de grafos, no de secuencia) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original de PyTorch) |
| Idiomas soportados | no disponible (dataset UPFD/GossipCop, predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch (`.pt`) para cargar con `torch.load` y `load_state_dict` |

## Arquitectura y entrenamiento

Cada checkpoint es un `state_dict` de PyTorch que debe instanciarse con `src.part2.models.build_model` del repositorio de codigo del autor (code.iiit.ac.in, commit a5ab590), usando el fichero `config/part2/config.yaml`. El modelo resultante se carga con `torch.load(path)` seguido de `load_state_dict`. Se guarda una copia por semilla (0 a 4) y por combinacion de arquitectura y caracteristica.

Las arquitecturas cubiertas son: un MLP sobre la representacion del nodo raiz (linea base sin estructura de grafo), GCN, GraphSAGE, GAT, BiGCN (Chen et al., 2021) y Bi-GCN TD/BU (Bian et al., 2020). El estudio de caracteristicas con GraphSAGE compara cuatro entradas: perfil de usuario (`profile`), embeddings de spaCy (`spacy`), embeddings de BERT (`bert`) y contenido (`content`). No se especifica en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion o ajuste fino adicional; esos datos solo estarian disponibles en el informe PDF incluido en el repositorio.

## Capacidades

- Clasificacion binaria de noticias (falsa o verdadera) sobre grafos de difusion de UPFD/GossipCop.
- Aprendizaje de representaciones de grafo con GCN, GraphSAGE, GAT y variantes bidireccionales (BiGCN, Bi-GCN TD/BU).
- Ablacion de caracteristicas: uso de perfil de usuario, embeddings de spaCy, embeddings de BERT o contenido textual.
- Linea base sin estructura de grafo (MLP sobre nodo raiz) para comparacion.
- Reproducibilidad multi-semilla: cinco semillas por configuracion con resultados de media y desviacion tipica.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- No es multilingue: el dataset de origen es en ingles y el modelo no procesa lenguaje de forma generativa.

## Casos de uso

- Investigacion academica en deteccion de desinformacion: los checkpoints sirven para reproducir los resultados del informe y comparar arquitecturas de GNN sobre UPFD sin reentrenar.
- Docencia en NLP avanzado: material de referencia para practicas sobre grafos de difusion, con cinco semillas por configuracion para estudiar varianza.
- Benchmark de arquitecturas GNN: comparacion controlada entre GCN, GraphSAGE, GAT, BiGCN y Bi-GCN TD/BU sobre la misma particion y caracteristicas.
- Estudio de caracteristicas: la ablacion con GraphSAGE (profile, spacy, bert, content) permite analizar que representacion aporta mas senal en la tarea.
- Punto de partida para ajuste fino: los `state_dict` pueden inicializar modelos en un pipeline propio que use el codigo del autor y el fichero de configuracion.
- Analisis de robustez multi-semilla: las cinco semillas por modelo permiten estimar intervalos de confianza y detectar configuraciones inestables.
- No es adecuado para despliegue en produccion de moderacion de contenido sin validacion adicional, dado que es un artefacto de asignatura y no un modelo empaquetado con pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card (media ± desviacion tipica sobre cinco semillas, conjunto de test de UPFD/GossipCop).

| Modelo | Caracteristica | Precision test | Macro-F1 test |
|---|---|---|---|
| MLP solo raiz | bert | 73,40 ± 0,53 | 73,26 ± 0,50 |
| GCN | bert | 96,78 ± 0,41 | 96,78 ± 0,41 |
| GraphSAGE | bert | 95,64 ± 0,97 | 95,64 ± 0,97 |
| GAT | bert | 93,92 ± 1,55 | 93,91 ± 1,55 |
| BiGCN (Chen et al., 2021) | bert | 96,43 ± 0,62 | 96,43 ± 0,62 |
| Bi-GCN TD/BU (Bian et al., 2020) | bert | 95,27 ± 0,27 | 95,27 ± 0,27 |

Ablacion de caracteristicas con GraphSAGE:

| Modelo | Caracteristica | Precision test | Macro-F1 test |
|---|---|---|---|
| GraphSAGE | profile | 96,12 ± 0,42 | 96,12 ± 0,42 |
| GraphSAGE | spacy | 95,43 ± 0,49 | 95,43 ± 0,49 |
| GraphSAGE | bert | 95,64 ± 0,97 | 95,64 ± 0,97 |
| GraphSAGE | content | 97,40 ± 0,21 | 97,40 ± 0,21 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,1 GB) sugiere modelos pequenos, pero no se especifica el numero de parametros por checkpoint.
- GPU recomendadas: no disponible; al ser GNN sobre grafos de UPFD, cabe esperar que una GPU consumer moderna (RTX 3060 o superior) sea suficiente, aunque no hay confirmacion en la model card.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: solo inferencia via PyTorch con el codigo del autor (`src.part2.models.build_model` y `config/part2/config.yaml`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de grafos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La model card incluye comparaciones internas entre las seis arquitecturas evaluadas (ver seccion de benchmarks), pero no referencias a otros repositorios o publicaciones con los que contrastar fuera del propio informe. Se indica "no disponible".

## Limitaciones y advertencias

- Es un artefacto de asignatura, no un modelo empaquetado para produccion: requiere el codigo del autor en una version concreta (commit a5ab590) y el fichero `config/part2/config.yaml` para reconstruir la arquitectura antes de cargar el `state_dict`.
- Solo clasifica noticias sobre grafos de difusion de UPFD/GossipCop; no procesa texto libre ni responde a instrucciones.
- El dataset de origen es en ingles y de una unica plataforma (GossipCop); el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de sobreajuste al dataset: las precisiones superiores al 96 % en varias configuraciones deben interpretarse en el contexto de UPFD, no como rendimiento general en deteccion de desinformacion.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a noticias adversarias o dominios distintos.
- No hay informacion sobre el numero de parametros, la composicion exacta del entrenamiento ni hiperparametros en la model card; esos detalles solo constan en el PDF del informe.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Repositorio con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Viv0605101/anlp-a3-gnn
- Codigo y resultados completos: https://code.iiit.ac.in/advanced-nlp/m26-assignment3-vidvathama.babu (commit a5ab590)
- Dataset UPFD: referenciado en la model card, sin URL directa disponible
