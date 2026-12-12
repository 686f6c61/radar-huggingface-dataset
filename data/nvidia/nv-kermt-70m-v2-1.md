# nvidia/NV-KERMT-70M-v2-1

## Resumen

Contrastive KERMT (Kinetic GROVER Multi-Task) es un modelo fundacional de tipo graph-transformer desarrollado por NVIDIA para el aprendizaje de representaciones químicas de moléculas y su uso en la predicción de propiedades ADMET (absorción, distribución, metabolismo, excreción y toxicidad) en el descubrimiento de fármacos. El modelo codifica un grafo molecular 2D en un espacio latente bajo un objetivo probabilístico conjunto que combina reconstrucción de SMILES, discriminación contrastiva en el lote y autosupervisión específica de química (contexto de átomo, contexto de enlace y predicción de grupos funcionales).

La versión v2.1 se ha preentrenado desde cero durante 100 épocas sobre un corpus de 10.059.020 moléculas que agrupa ZINC15 y ChEMBL como base (siguiendo el protocolo de Rong et al. 2020) junto con Biogen ADMET, ExpansionRX, ChEMBL-MT y tres fuentes de citocromo P450 (CYP). Respecto a v2.0, introduce un nuevo conjunto de pesos entrenado con la corrección de padding de grafo (`--zero_pad_row`), que elimina un defecto heredado de la implementación original de GROVER por el que el embedding de una molécula dependía de las demás moléculas de su lote.

El checkpoint liberado es un backbone preentrenado de aproximadamente 70 millones de parámetros, pensado para fine-tuning sobre conjuntos ADMET multi-endpoint etiquetados, extracción de características en pipelines de predicción de propiedades o como línea base en investigación de representación molecular. Es relevante porque ofrece una alternativa abierta y comercialmente usable (bajo acuerdo de modelo de NVIDIA) a encoders propietarios en un dominio donde la calidad de la representación previa condiciona el rendimiento del fine-tuning con datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph-transformer (GROVER), encoder de grafo molecular 2D con objetivo contrastivo |
| Parametros totales | ~70M (según nombre del checkpoint; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo sobre grafos, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada: grafos moleculares / SMILES; no es un modelo de lenguaje) |
| Licencia | NVIDIA Open Model Agreement (pesos); código Apache 2.0; menciones adicionales a CC BY 4.0 y MIT en la model card |
| Formato de pesos | No disponible (repo de 0.3 GB; librería `bionemo`; probablemente checkpoints PyTorch, sin confirmar) |
| Pipeline | graph-ml |
| Librería | bionemo |
| Fecha de publicación | 11/12/2026 |
| Corpus de preentrenamiento | 10.059.020 moléculas |

## Arquitectura y entrenamiento

La arquitectura es un graph-transformer basado en GROVER (Rong et al., NeurIPS 2020), que opera sobre grafos moleculares 2D. El modelo se preentrena con un objetivo probabilístico conjunto en el que cada componente se formula como un factor de log-probabilidad con peso unitario: reconstrucción de SMILES, discriminación contrastiva dentro del lote (in-batch contrastive) y tres tareas de autosupervisión químicas (contexto de átomo, contexto de enlace y predicción de grupos funcionales). La arquitectura de red es idéntica a la de v2.0; los vocabularios de propiedades contextuales y de SMILES son más grandes porque se derivan del corpus ampliado, y los ficheros de vocabulario incluidos son específicos de este checkpoint.

El preentrenamiento se realizó desde cero durante 100 épocas sobre 10.059.020 moléculas, combinando un pool base ZINC15 + ChEMBL con Biogen ADMET, ExpansionRX, ChEMBL-MT y tres fuentes de CYP (OpenADMET CYP challenge, PubChem BioAssay AID 1851 y los conjuntos de sustratos CYP de Carbon-Mangels). Los splits de validación y test de cada fuente etiquetada se excluyeron del corpus antes del entrenamiento, de modo que ninguna molécula de evaluación downstream se ve durante el preentrenamiento. La innovación técnica principal de v2.1 es la corrección `--zero_pad_row`, que hace que el embedding de una molécula sea independiente de la composición del lote, eliminando un sesgo de batching del GROVER original.

## Capacidades

- Codificación de moléculas representadas como grafos 2D en embeddings latentes de dimensión fija.
- Reconstrucción de SMILES a partir de la representación latente.
- Predicción de propiedades moleculares tras fine-tuning supervisado (endpoints ADMET).
- Autosupervisión química: contexto de átomo, contexto de enlace y grupos funcionales.
- Aprendizaje contrastivo: representaciones útiles para similitud y recuperación de moléculas.
- Extracción de características para pipelines de predicción de propiedades (feature extractor congelado).
- Fine-tuning multi-tarea sobre conjuntos ADMET con múltiples endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Predicción de propiedades ADMET en fases tempranas de descubrimiento: fine-tuning del backbone sobre datasets internos etiquetados (permeabilidad, solubilidad, unión a proteínas, toxicidad) para priorizar compuestos antes de ensayos húmedos.
- Predicción de metabolismo mediado por citocromo P450: el corpus de preentrenamiento incluye tres fuentes de CYP, por lo que la representación está sesgada hacia este dominio y el fine-tuning sobre inhibición o sustrato CYP requiere menos datos.
- Filtrado virtual de librerías químicas: usar el encoder congelado como extractor de características y entrenar clasificadores ligeros sobre millones de compuestos para descartar candidatos con perfil ADMET desfavorable.
- Investigación en representación molecular: servir como línea base reproducible (checkpoint público, código Apache 2.0) para comparar objetivos de preentrenamiento en tareas de propiedad molecular.
- Aprendizaje multi-tarea con datos escasos: el preentrenamiento sobre más de 10 millones de moléculas permite fine-tuning con pocas muestras por endpoint, habitual en DMPK.
- Integración en pipelines de quimioinformática: el modelo consume grafos moleculares derivados de SMILES, por lo que encaja en flujos existentes de RDKit y en procesos batch de evaluación de propiedades.
- Estudio de similitud y agrupamiento molecular: los embeddings contrastivos permiten búsqueda de vecinos y clustering de librerías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~70M parámetros en FP32 el peso ronda los 0,28 GB, y en FP16 los 0,14 GB, pero son estimaciones derivadas del tamaño, no datos del autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería poder ejecutar el modelo, aunque no hay confirmación oficial.
- GPU de consumo: previsiblemente cabe en tarjetas consumer (RTX 3060 en adelante), si bien no se confirma en la model card.
- Opciones de despliegue: librería `bionemo`; el código de inferencia y utilidades se distribuye en github.com/NVIDIA-BioNeMo/KERMT (tag v2.1.0). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un graph-transformer).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NV-KERMT-70M-v2-1 (este) | ~70M | No aplica (grafos) | Representación molecular / ADMET | NVIDIA Open Model Agreement | Hugging Face, NGC, GitHub |
| KERMT v2.0 | No disponible | No aplica (grafos) | Representación molecular / ADMET | NVIDIA Open Model Agreement | Hugging Face, NGC |
| GROVER (Rong et al. 2020) | No disponible en la información | No aplica (grafos) | Representación molecular | No disponible | Paper NeurIPS 2020 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a procedencia, licencia y disponibilidad.

## Limitaciones y advertencias

- El checkpoint es un backbone preentrenado: no produce predicciones ADMET directamente; requiere fine-tuning sobre datos etiquetados del endpoint de interés.
- Los vocabularios de propiedades contextuales y SMILES son específicos de este checkpoint; mezclarlos con los de v2.0 u otras versiones puede producir resultados incorrectos.
- El corpus de preentrenamiento está sesgado hacia química de fármacos pequeños (ZINC15, ChEMBL) y hacia el dominio CYP; el rendimiento en química fuera de ese espacio (péptidos, macromoléculas, compuestos inorgánicos) no está caracterizado.
- Riesgo de sobreajuste a los dominios de las fuentes de preentrenamiento y de transferencia limitada a endpoints muy distintos de los vistos.
- No es un modelo de lenguaje: no procesa texto libre, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Uso comercial permitido bajo el NVIDIA Open Model Agreement; el código fuente se rige por Apache 2.0, pero los pesos tienen términos propios que deben revisarse antes de producción.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a moléculas adversariales o fuera de distribución.
- No hay datos publicados de benchmarks ni de latencia, lo que dificulta estimar el coste real de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NV-KERMT-70M-v2-1
- Repositorio de código: https://github.com/NVIDIA-BioNeMo/KERMT
- Release v2.1.0: https://github.com/NVIDIA-BioNeMo/KERMT/releases/tag/v2.1.0
- NGC (KERMT Contrastive v2.1): https://catalog.ngc.nvidia.com/orgs/nvidia/teams/clara/models/kermt-contrastive
- Versión anterior v2.0 en Hugging Face: https://huggingface.co/nvidia/NV-KERMT-70M-v2
- Paper de Contrastive KERMT: https://arxiv.org/abs/2606.11508
- Paper de KERMT v1: https://arxiv.org/abs/2510.12719
- Paper de GROVER (NeurIPS 2020): https://papers.nips.cc/paper/2020/hash/3fe230348e9a12c13120749e3f9fa4cd-Abstract.html
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en
- Licencia MIT: https://opensource.org/license/mit
