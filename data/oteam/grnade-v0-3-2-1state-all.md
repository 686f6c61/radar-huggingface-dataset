# oteam/grnade-v0.3.2-1state-all

## Resumen

gRNAde v0.3.2 (variante `1state-all`) es un modelo de *inverse folding* de ARN: dado un esqueleto tridimensional de ARN (y opcionalmente una estructura secundaria en notacion dot-bracket), predice una secuencia de nucleotidos compatible con esa geometria. El modelo esta publicado en el Hub por el equipo OFoldX (`oteam`) como implementacion no oficial del trabajo gRNAde de Chaitanya K. Joshi et al. (arXiv:2305.14749) y del trabajo posterior sobre diseno generativo de estructura y funcion con gRNAde.

Arquitectonicamente emplea un codificador Geometric Vector Perceptron (GVP) seguido de un decodificador autorregresivo de nucleotidos, con representacion de tres beads por nucleotido (P, C4' y N1/N9). La variante v0.3.2 construye el grafo a partir de vecinos mas cercanos en 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto, sin aristas explicitas de pares de bases, a diferencia de v1.

Tiene 2,157 millones de parametros por bloque de configuracion (4 bloques de codificador y 4 de decodificador), lo que lo hace muy ligero para ejecucion en CPU o GPU de consumo. Es relevante para investigacion en biologia estructural computacional y diseno de ARN terapeutico o sintetico, aunque se distribuye bajo AGPL-3.0 y con soporte limitado a la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (Geometric Vector Perceptron) multicapa + decodificador autorregresivo de nucleotidos; grafo de vecinos 3D en v0.3.2 |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre grafos de residuos; no se especifica ventana en tokens) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precision original) |
| Idiomas soportados | no aplica (modelo biologia, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo con tamano 0.0 GB reportado) |

## Arquitectura y entrenamiento

gRNAde combina un codificador GVP que procesa grafos de esqueleto de ARN con un decodificador autorregresivo que genera la secuencia nucleotido a nucleotido. Cada residuo se representa con tres beads (P, C4' y N1/N9). En v1 el grafo incluye aristas 1D de orden en esqueleto, aristas 2D de pares de bases (incluidos pseudoknots) y aristas espaciales 3D opcionales; v0.3.2 sustituye esas aristas por vecinos mas cercanos en 3D con codificaciones posicionales de distancia y de offset a lo largo del esqueleto, sin aristas explicitas de pares de bases.

La variante `1state-all` se entrena con una unica conformacion por ejemplo (frente a las variantes de 2, 3 y 5 estados del mismo release), y el sufijo `all` distingue una variante de datos de entrenamiento (`das` y `multi` son las otras). El entrenamiento esta orientado a replegar secuencias sobre esqueletos dados; el detalle exacto de tokens, composicion de dataset y si hubo RLHF/DPO no esta disponible en la model card proporcionada.

## Capacidades

- Prediccion de secuencias de ARN compatibles con un esqueleto 3D dado (inverse folding).
- Condicionamiento opcional por estructura secundaria en notacion dot-bracket.
- Generacion de multiples candidatos por esqueleto con temperatura configurable y puntuaciones asociadas por candidato.
- Diseno multi-conformacion (segun la variante y el pipeline; esta variante concreta es de 1 estado).
- Soporte de seleccion de cadena (`instance_id`) en estructuras con multiples instancias de ARN.
- Salida con nombres de secuencia y puntuaciones de scoring por candidato en `result.records`.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Diseno de RNAs artificiales con plegado deseado: dado un backbone en `.cif`, el pipeline `ofoldx.pipeline("design", ...)` devuelve candidatos de secuencia puntuados, util en laboratorios de biologia sintetica para priorizar sintesis.
- Optimizacion de aptameros y riboswitches: el modelo predice secuencias compatibles con el esqueleto del aptamero unido a su ligando, reduciendo el espacio de busqueda experimental.
- Rediseno de regiones de ARN viral o regulatorio: a partir de estructuras cristalograficas o criogenicas, se generan variantes de secuencia que preservan la geometria del sitio funcional.
- Pipeline de alto rendimiento con scoring: los candidatos y sus puntuaciones permiten filtrar por confianza antes de pasar a simulaciones de dinamica molecular o a validacion en laboratorio.
- Integracion en frameworks de diseno computacional: el modelo es ligero (2,157 M de parametros) y se puede ejecutar dentro de librerias Python junto a otras herramientas de diseno de ARN.
- Fine-tuning sobre estructuras propias: al ser de codigo abierto y tamano reducido, un grupo de investigacion puede adaptarlo a familias concretas de ARN con sus datos estructurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB en precision estandar para 2,157 M de parametros en pesos de 32 bits (aprox. 8,6 MB de pesos en float32, mas overhead); no se proporciona cifra oficial.
- GPU recomendadas: cualquier GPU moderna; no hay requisitos especificos documentados en la informacion disponible.
- Cabe en GPU de consumo: si, por tamano del modelo (2,157 M de parametros).
- Opciones de despliegue: libreria `ofoldx` (dependencia declarada), pipeline `ofoldx.pipeline("design", ...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card reporta estimaciones FLOPs/MACs del orden de 0.009 G/0.004 G para una entrada sintetica pequena, medida con utilidades de `multimolecule`.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada solo se enumeran variantes del propio gRNAde (v1, v1 con ODesign y las variantes de 1, 2, 3 y 5 estados de v0.3.2), sin datos de modelos externos comparables ni sus metricas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/grnade-v0.3.2-1state-all (este) | 2,157 M | n/a | AGPL-3.0 | Hugging Face (16 descargas, 0 likes) |
| oteam/grnade (v1) | 2,157 M | n/a | no disponible en la info | Hugging Face |
| oteam/grnade-odesign (v1 + ODesign) | no disponible | n/a | no disponible en la info | Hugging Face |
| oteam/grnade-v0.3.2-3state-all | no disponible | n/a | AGPL-3.0 (misma familia) | Hugging Face |

## Limitaciones y advertencias

- Es una implementacion NO OFICIAL: el equipo autor de gRNAde no escribio esta model card; la reproduccion de los resultados del paper no esta garantizada.
- Licencia AGPL-3.0: uso comercial permitido bajo obligaciones copyleft fuertes; para productos propietarios es necesario revisar el cumplimiento o contactar con los autores.
- El modelo predice secuencias, no valida su plegado real: los candidatos deben verificarse con metodos de prediccion estructural o experimental.
- Variante de 1 estado: no incorpora contexto de conformaciones multiples, por lo que no modela directamente cambios conformacionales.
- La representacion v0.3.2 no usa aristas explicitas de pares de bases; para RNAs cuya funcionalidad dependa de pseudoknots o de la topologia 2D conviene revisar variantes o validacion adicional.
- Idioma: no aplica, es un modelo biologico; la documentacion y los datos estan en ingles.
- Riesgo de sesgo: no documentado; los sesgos derivarian del conjunto de estructuras de entrenamiento, no descrito en la informacion disponible.
- Dependencia de libreria: requiere `ofoldx`; no hay versiones GGUF ni cuantizaciones listadas en el Hub.
- Descargas muy bajas (16) y sin likes: poca validacion comunitaria; se recomienda revisar el repositorio oficial `chaitjo/geometric-rna-design` antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Repositorio de codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Paper original: https://arxiv.org/abs/2305.14749
- Paper posterior (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Libreria `ofoldx`: https://ofoldx.valtech.ai/
- Variantes relacionadas: https://huggingface.co/oteam/grnade, https://huggingface.co/oteam/grnade-odesign, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
