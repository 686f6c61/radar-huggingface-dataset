# SZLHOLDINGS/salad-governed-distill-27b-qlora-r1

## Resumen

SZLHOLDINGS/salad-governed-distill-27b-qlora-r1 es un adaptador LoRA (QLoRA) publicado por la organizacion SZLHOLDINGS sobre el modelo base Qwen/Qwen3.8-27B, orientado a generacion de texto conversacional. El repositorio se presenta bajo el nombre de visualizacion "Qhapaq governed-distill-27b-qlora-r1", etiquetado como adaptador de tipo PEFT con pesos en safetensors y entrenado mediante SFT con TRL.

Su relevancia practica es limitada y debe evaluarse con cautela: la propia model card declara que es un "training report only" y muestra un recibo de evaluacion con estado FAIL, ademas de una comprobacion de afirmaciones que marca como fallida la carga de pesos fusionados. El autor etiqueta el modelo como "MEASURED" pero no aporta resultados de benchmarks de rendimiento.

El tamano del repositorio es de 4,2 GB, coherente con un adaptador QLoRA de rango bajo y no con un modelo completo de 27B. La licencia declarada es Apache 2.0 y los idiomas soportados no estan especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer (base Qwen/Qwen3.8-27B) |
| Parametros totales | No disponible (adaptador; el base se denomina 27B en el nombre del repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA (QLoRA) montado sobre Qwen/Qwen3.8-27B. La model card indica el uso de TRL y SFT como metodo de ajuste, en el marco de un proceso denominado "governed distillation" con un curriculum de entrenamiento identificado como SZLHOLDINGS/ring-curriculum-v1. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El repositorio incluye varios recibos de auditoria (training_report.json, manifiestos holo y firmas) y un recibo de evaluacion de un estudiante de la familia GovernedDistill-0.8B-v1 con resultado FAIL, correspondiente a otro modelo (el repositorio de ese estudiante fue retirado del Hub el 2026-11-25). La "claim check" de la propia card marca como FALLIDA la afirmacion de pesos fusionados o carga directa, lo que indica que el adaptador no esta verificablemente listo para uso como modelo fusionado. No hay informacion tecnica sobre atencion lineal, decodificacion especulativa u otras innovaciones.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation), condicionada a cargar el adaptador sobre el base Qwen/Qwen3.8-27B.
- Ajuste mediante SFT, por lo que se espera seguimiento de instrucciones en la medida en que lo permita el base, aunque no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Experimentacion con adaptadores LoRA sobre Qwen3.8-27B: el artefacto sirve para reproducir el flujo PEFT/TRL y valorar si el curriculum "ring-curriculum-v1" aporta algo al base en tareas controladas.
- Prototipos conversacionales en investigacion: permite cargar el adaptador junto al base y comparar respuestas antes y despues del ajuste en un cuaderno de evaluacion interno.
- Auditoria de artefactos y trazabilidad: el repositorio incluye recibos, manifiestos y firmas que pueden usarse como ejemplo de pipeline de verificacion de modelos (receipts-first) en entornos de gobierno de IA.
- Generacion de texto asistida en entornos de bajo riesgo: con el adaptador montado sobre el base, tareas de resumen o redaccion exploratoria, siempre tras validar manualmente la calidad dado que no hay benchmarks.
- Linea base para destilacion gobernada: el curriculum y los recibos pueden servir de referencia para diseñar experimentos de destilacion con modelos pequenos (la familia GovernedDistill-0.8B), partiendo del recibo FAIL para corregir el proceso.
- Evaluacion comparativa de adaptadores: como ejemplo de caso de estudio sobre como auditar afirmaciones de model cards (la propia card marca afirmaciones fallidas), util para equipos que revisan modelos de terceros antes de adoptarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento del modelo en la informacion disponible. La unica metrica publicada es un recibo de evaluacion con estado FAIL correspondiente a SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1 (modelo distinto, actualmente retirado del Hub), con 46 ejemplos aceptados por el filtro y decodificacion restringida por copia; no es un benchmark estandar ni valida este adaptador de 27B.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base Qwen/Qwen3.8-27B y de la cuantizacion; no disponible en la informacion. El adaptador en si ocupa ~4,2 GB en el repositorio (pesos safetensors del adaptador).
- GPU recomendadas: no disponibles en la informacion; por el tamano nominal del base (27B) se requeririan GPU de gran memoria (A100/H100 o multiples consumer) para precision completa, pero no hay datos confirmados.
- Cabe en GPU consumer: no disponible; un modelo de 27B en 16 bits no cabe en una GPU de 24 GB sin cuantizacion, y no se aportan cuantizaciones del adaptador ni del base en este repositorio.
- Opciones de despliegue: la libreria declarada es PEFT con transformers; vLLM, llama.cpp, Ollama o TGI no estan verificados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-governed-distill-27b-qlora-r1 (este) | Adaptador sobre base 27B | No disponible | Sin benchmarks; recibo FAIL en modelo relacionado | Apache 2.0 | Hub, 178 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre) | No disponible | No disponible | No disponible en la informacion | Hub (modelo base referenciado) |
| SZL-GovernedDistill-0.8B-v1 | 0.8B (segun nombre) | No disponible | Recibo FAIL | No disponible | Repo retirado del Hub el 2026-11-25 |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card se autodeclara "training report only": no hay evidencia de que el adaptador este listo para produccion.
- La comprobacion de afirmaciones del propio repositorio marca como FALLIDA la afirmacion de pesos fusionados o carga directa; verificar el modo de uso antes de integrarlo.
- El recibo de evaluacion relacionado registra FAIL; no hay benchmarks estandar que demuestren mejoria sobre el base.
- Idiomas, contexto y capacidades de tool calling no estan especificados: no asumir soporte multilingue ni de agentes.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un adaptador SFT sin evaluaciones publicadas, debe validarse en el dominio de uso.
- Licencia Apache 2.0 declarada en YAML, pero conviene verificar la licencia del modelo base Qwen3.8-27B antes de uso comercial.
- El repositorio incluye artefactos de auditoria y nombres de visualizacion (Qhapaq) sin relacion tecnica con el contenido; el nombre real del repo es el ID de Hugging Face.
- Sesgos: no disponibles; no hay estudio de sesgos publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Training report: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/main/training_report.json
- Recibo de evaluacion (dataset): https://huggingface.co/datasets/SZLHOLDINGS/model-eval-receipts/blob/main/governed-distill-w30-student-eval-20261107.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/holo-manifest-v1-1.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
