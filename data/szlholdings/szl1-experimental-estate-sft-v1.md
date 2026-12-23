# SZLHOLDINGS/szl1-experimental-estate-sft-v1

## Resumen

`SZLHOLDINGS/szl1-experimental-estate-sft-v1` es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS el 26 de noviembre de 2026, entrenado sobre un modelo base identificado en la metadata del Hub como `SZLHOLDINGS/szl1-experimental-massed-20261104`, aunque la propia model card marca el campo `base` como `UNKNOWN`. Se trata de un ajuste fino supervisado (SFT) de caracter experimental, generado a partir de un volumen interno de entrenamiento ("estate training volume harvest", ola w33, reanudacion r16) y no de un pipeline de preentrenamiento desde cero.

El adaptador esta pensado para generacion de texto conversacional en ingles y se distribuye con licencia `qwen-research`, lo que sugiere herencia de la familia Qwen (la model card enlaza la licencia de Qwen2.5-3B-Instruct), si bien no se confirma de forma explicita el modelo base exacto. El repositorio es de tamano practicamente nulo (0.0 GB reportados) y cuenta con 57 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada y de caracter interno: la propia card indica explicitamente que "no se hacen afirmaciones de calidad" y que los datos de entrenamiento provienen de un recibo (`model_receipt.json`) con estado `ok`, 200 pasos y una perdida que pasa de 18.03 a 6.08. Es, por tanto, un artefacto de trazabilidad y auditoria mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base no confirmado; arquitectura del base no disponible |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y la card no lo declara) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en` en la metadata del Hub) |
| Licencia | `qwen-research` (etiquetada como `other` con `license_name: qwen-research`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (indicado como "r16 resume" en la card) acoplado a un modelo base cuya identidad exacta no se declara: la metadata del Hub apunta a `SZLHOLDINGS/szl1-experimental-massed-20261104`, mientras que la propia model card marca el campo `base` como `UNKNOWN` y describe la ruta de origen como una copia local en un volumen de entrenamiento ("local estate copy, not an HF id"). No se especifica la arquitectura subyacente (transformer denso, MoE, hibrida, etc.), ni el numero de parametros del base, ni la longitud de contexto.

El entrenamiento consistio en 200 pasos de SFT sobre el dataset `SZLHOLDINGS/khipu-scholars-sft-v2` (fichero `data/sft-v2-clean.jsonl`), con una perdida inicial de 18.028 y final de 6.084 (ratio 0.34), ejecutado en `gpu=0` segun `model_receipt.json`. No se documentan tecnicas de RLHF, DPO, decodificacion especulativa ni innovaciones de atencion. La card no reporta composicion del dataset, numero de tokens ni hiperparametros mas alla del rango del LoRA y los pasos.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Ajuste fino supervisado sobre un base no confirmado; las capacidades heredadas del base no estan documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Trazabilidad de entrenamiento mediante recibo (`model_receipt.json`) y etiquetas de auditoria (`szl-audit:2026-12-21`).

## Casos de uso

- Auditoria y trazabilidad de experimentos de ajuste fino: el repositorio incluye un recibo con perdida inicial y final, pasos y dataset, lo que permite reproducir y verificar el entrenamiento en un pipeline interno de gobernanza de modelos.
- Investigacion sobre adaptadores LoRA de rango 16: util como referencia para estudiar la dinamica de perdida (18.03 a 6.08 en 200 pasos) en tareas de SFT sobre datasets pequenos.
- Pruebas de integracion con PEFT: sirve para validar flujos de carga de adaptadores (`library_name: peft`) en entornos de desarrollo antes de desplegar adaptadores en produccion.
- Generacion de texto conversacional en ingles en entornos de laboratorio: puede emplearse para evaluar la calidad del base subyacente antes de decidir si se promociona el adaptador.
- Comparacion de estrategias de reanudacion de entrenamiento ("r16 resume"): permite contrastar el efecto de reanudar un LoRA frente a entrenarlo desde cero en la misma ola (w33).
- Documentacion de linaje de modelos: el campo `szl-kind:adapter` y las etiquetas de auditoria facilitan el inventario de artefactos derivados dentro de una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de calidad ("no quality claims made on this card") y solo reporta metricas de entrenamiento (perdida inicial 18.028, perdida final 6.084, 200 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del Hub no esta verificado y la card advierte de no inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible; el recibo solo registra `gpu=0` durante el entrenamiento, sin especificar modelo.
- Compatibilidad con GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base mediante la libreria `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA experimentales sobre bases no confirmados) ni datos de rendimiento que permitan establecer una comparacion cuantitativa. Como referencia de licencia, la card enlaza la licencia de Qwen2.5-3B-Instruct, pero no confirma que ese sea el modelo base.

## Limitaciones y advertencias

- La model card declara explicitamente que no se hacen afirmaciones de calidad sobre el adaptador.
- El modelo base figura como `UNKNOWN` en la propia card, aunque la metadata del Hub apunta a `SZLHOLDINGS/szl1-experimental-massed-20261104`; esta discrepancia impide reproducir el entrenamiento con certeza.
- El recuento de parametros del Hub no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La licencia `qwen-research` impone restricciones de uso comercial propias de la familia Qwen; debe revisarse el enlace de licencia antes de cualquier despliegue en produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Longitud de contexto no declarada, lo que impide planificar cargas de trabajo con ventanas largas.
- El repositorio reporta 0.0 GB de tamano y solo 57 descargas, lo que sugiere un artefacto de caracter interno y sin validacion externa.
- La etiqueta `szl-audit:2026-12-21` y el esquema `szl.train.receipt/v1` son propios del autor; no equivalen a una certificacion de calidad ni a un estado de promocion a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl1-experimental-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl1-experimental-estate-sft-v1/blob/622858b5026b961ddbef197fb26a2c31cbf2eeb6/model_receipt.json
- Licencia de referencia (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Modelo base referenciado en metadata: https://huggingface.co/SZLHOLDINGS/szl1-experimental-massed-20261104
- Dataset citado en el recibo: https://huggingface.co/datasets/SZLHOLDINGS/khipu-scholars-sft-v2
