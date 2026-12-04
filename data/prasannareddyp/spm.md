# prasannareddyp/SPM

## Resumen

SPM (Shuffle PatchMix) no es un modelo generativo ni un modelo fundacional, sino una coleccion de modelos fuente (source models) publicados como material reproducible del articulo de ICIP 2025 "Shuffle PatchMix Augmentation with Confidence-Margin Weighted Pseudo-Labels for Enhanced Source-Free Domain Adaptation". El repositorio contiene los pesos de los clasificadores de imagen entrenados en el dominio fuente de cuatro benchmarks de adaptacion de dominio: PACS, VisDA-C, DomainNet-126, Office-31 y Office-Home.

El problema que aborda es el de la adaptacion de dominio sin acceso al dominio fuente (source-free domain adaptation, SFDA): dado un modelo ya entrenado en un dominio etiquetado, adaptarlo a un dominio objetivo sin etiquetas y sin poder volver a ver los datos originales. Los modelos aqui publicados son el punto de partida imprescindible para reproducir los experimentos del metodo propuesto, que combina un aumento de datos basado en mezcla de parches (Shuffle PatchMix) con pseudo-etiquetas ponderadas por margen de confianza.

Los backbones son ResNet-18, ResNet-50 y ResNet-101, con un tamano total de repositorio de 1.6 GB, lo que corresponde a pesos de clasificacion de imagen en formato PyTorch. La relevancia es acotada pero clara: sirve a investigadores que quieran reproducir o comparar resultados de SFDA sobre clasificacion de imagenes, no a desarrolladores que busquen un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes residuales (ResNet-18, ResNet-50, ResNet-101) para clasificacion de imagen |
| Parametros totales | No disponible de forma agregada; depende del backbone por dataset (ResNet-18, ResNet-50 o ResNet-101) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (`pytorch`, libreria declarada en la model card) |

## Arquitectura y entrenamiento

Cada modelo fuente es un clasificador de imagen convolucional con backbone residual, elegido por dataset: ResNet-18 para PACS, ResNet-101 para VisDA-C y ResNet-50 para DomainNet-126, Office-31 y Office-Home. El entrenamiento se realiza sobre el dominio fuente etiquetado de cada benchmark; el repositorio no documenta el numero de epocas, el regimen de aumentos ni los hiperparametros exactos, por lo que esos datos deben consultarse en el articulo y en el repositorio de codigo.

La innovacion tecnica del trabajo no reside en la arquitectura del modelo fuente, sino en el procedimiento de adaptacion: un aumento Shuffle PatchMix que recombina parches entre imagenes y pseudo-etiquetado ponderado por margen de confianza para la adaptacion sin fuente. Los pesos publicados son el insumo de ese procedimiento, no el resultado de la adaptacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas equivalentes, algo por otra parte ajeno a un clasificador de vision.

## Capacidades

- Clasificacion de imagenes en las clases de cada benchmark (PACS, VisDA-C, DomainNet-126, Office-31, Office-Home).
- Extraccion de caracteristicas visuales mediante los backbones ResNet subyacentes.
- Punto de partida para adaptacion de dominio sin fuente (SFDA) con el metodo SPM.
- Evaluacion comparativa de metodos de SFDA sobre los mismos dominios fuente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Reproduccion de experimentos de SFDA: descargar los pesos con `hf download prasannareddyp/SPM --local-dir output` y ejecutar el pipeline del repositorio de codigo para obtener las cifras del articulo sobre PACS, VisDA-C, DomainNet-126, Office-31 y Office-Home.
- Comparacion de metodos de adaptacion sin fuente: usar estos modelos fuente como referencia fija y evaluar sobre ellos variantes de pseudo-etiquetado o aumentos de datos.
- Investigacion en aumento de datos: el parche Shuffle PatchMix se puede aislar y probar sobre los clasificadores ResNet publicados para medir su efecto en dominios objetivo.
- Transferencia a un dominio propio: partir del modelo fuente del benchmark mas cercano y aplicar el procedimiento de adaptacion sobre imagenes sin etiquetar del dominio destino.
- Docencia y formacion: servir de ejemplo reproducible de un pipeline completo de adaptacion de dominio con pesos publicos y codigo asociado.
- Baseline en publicaciones: citar y utilizar estos pesos como linea base de clasificacion en trabajos que comparen tecnicas de domain adaptation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo lista los backbones por dataset y enlaza al articulo (arXiv:2505.24216) y al repositorio de codigo para las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de backbone, ResNet-18 requiere del orden de cientos de MB, ResNet-50 alrededor de 100 MB en pesos y ResNet-101 aproximadamente el doble.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia de estos clasificadores; para reentrenamiento o adaptacion se recomienda una GPU de 16 GB o superior.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar estos modelos.
- Opciones de despliegue: PyTorch nativo (libreria declarada); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPM (este repositorio) | Clasificador de imagen / modelos fuente SFDA | ResNet-18/50/101 | No aplica | MIT | Hugging Face + GitHub |
| Modelos fuente de SHOT | Clasificador de imagen / baseline SFDA | ResNet-50/101 | No aplica | Segun repositorio original | GitHub |
| Modelos fuente de NRC | Clasificador de imagen / baseline SFDA | ResNet-50/101 | No aplica | Segun repositorio original | GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas con estos u otros metodos de SFDA.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo clasifica las clases de los benchmarks para los que fue entrenado.
- No incluye los modelos adaptados ni los resultados del metodo SPM; unicamente los modelos fuente.
- No se documentan sesgos, composicion del dataset ni evaluaciones de robustez o equidad.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de sobreconfianza en clases fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los benchmarks.
- Los pesos dependen de la estructura de directorios `output/<dataset>/source/` que espera el codigo; un uso fuera de ese pipeline requiere adaptacion manual.
- No hay informacion sobre cuantizacion, exportacion a otros formatos ni soporte de produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/prasannareddyp/SPM
- Articulo (arXiv): https://arxiv.org/abs/2505.24216
- Codigo: https://github.com/PrasannaPulakurthi/SPM
