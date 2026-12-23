# SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1

## Resumen

SZL-Khipu-1.5B-estate-sft-v1 es un adaptador LoRA publicado por SZLHOLDINGS sobre un modelo base denominado SZL-Khipu-1.5B, entrenado mediante ajuste supervisado (SFT) sobre un volumen de datos interno de la organizacion ("estate training volume"). El repositorio contiene unicamente los pesos del adaptador en formato PEFT/safetensors, no un modelo completo, y esta etiquetado como `text-generation` con licencia Apache 2.0.

La model card es explicitamente conservadora: declara que no se hacen afirmaciones de calidad ("no quality claims made on this card") y que el modelo base figura como `UNKNOWN` en el YAML. El recibo de entrenamiento (`model_receipt.json`) registra 200 pasos, una perdida inicial de 13,65 y final de 13,01 (ratio 0,95), lo que indica que la perdida apenas vario durante el entrenamiento. El nombre "Amawta" es una propuesta de denominacion en el registro de Chakana, solo de caracter display, sin promocion efectiva del modelo.

Por su naturaleza (adaptador LoRA de bajo rango sobre un modelo de 1,5B, con entrenamiento minimo y sin evaluacion publicada), se trata de un artefacto experimental o de trazabilidad interna mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer de 1,5B (arquitectura exacta del base no disponible) |
| Parametros totales | No disponible (el adaptador es de rango r16; el tamano del modelo base es 1,5B segun el nombre del repo, no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (`r16 resume`) sobre un modelo base de 1,5B cuyo identificador en el YAML aparece como `UNKNOWN`; la card indica que la ruta de origen del modelo base era una ruta local del volumen de entrenamiento ("local estate copy, not an HF id"). No se documenta la arquitectura interna del modelo base (tipo de atencion, capas, tokenizador ni datos de preentrenamiento).

El entrenamiento consistio en SFT sobre un volumen de datos interno ("estate training volume", ola w33). El recibo registra 200 pasos, `loss_first` = 13,652, `loss_min` = 12,926 y `loss_last` = 13,009, con un tiempo de ejecucion de 155,1 segundos en GPU 0. La reduccion de perdida es marginal (ratio 0,95), lo que sugiere un ajuste muy limitado o datos de entrenamiento poco alineados con la tarea. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles (unica capacidad declarada en el pipeline `text-generation`).
- Ajuste de dominio sobre el modelo base mediante LoRA; las capacidades efectivas heredadas del base no estan documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con adaptadores LoRA: el repositorio sirve como ejemplo reproducible de un adaptador PEFT r16 con recibo de entrenamiento incluido, util para validar pipelines de SFT internos antes de escalar a modelos mayores.
- Trazabilidad y auditoria de artefactos: al incluir `model_receipt.json` con hashes y metricas, puede emplearse como caso de estudio de gobernanza de modelos ("measured truth doctrine") en entornos de investigacion.
- Pruebas de carga de adaptadores en frameworks PEFT: permite verificar la integracion de `PeftModel.from_pretrained` sobre el base correspondiente en entornos de desarrollo.
- Fines educativos sobre ajuste fino: sirve para ilustrar como se interpreta una curva de perdida practicamente plana (ratio 0,95) y por que no debe desplegarse un adaptador sin evaluacion.
- Base para reentrenamiento: puede tomarse como punto de partida para continuar el SFT con datos adicionales si se dispone del modelo base original.
- Evaluacion comparativa de metodologias SFT: util como linea base negativa en estudios sobre eficacia de LoRA con pocos pasos.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna tarea orientada al usuario final, dado que no hay evaluacion de calidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de entrenamiento registrada en `model_receipt.json`:

| Metrica | Valor |
|---|---|
| Pasos | 200 |
| Loss inicial | 13,652 |
| Loss minima | 12,926 |
| Loss final | 13,009 |
| Ratio loss_final / loss_first | 0,95 |
| Tiempo de ejecucion | 155,1 s (GPU 0) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa, un modelo base de 1,5B en precision FP16 requiere aproximadamente 3-4 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1-1,5 GB; el adaptador LoRA anade una sobrecarga minima. Estos valores son estimaciones genericas y no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Para un base de 1,5B, cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) seria suficiente en teoria, pero no hay datos del autor.
- Cabe en GPU consumer: probablemente si, segun el tamano nominal del base, pero no verificado.
- Opciones de despliegue: el adaptador requiere cargarse con PEFT sobre el modelo base; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato safetensors de adaptador no es directamente utilizable por llama.cpp sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni resultados de evaluacion que permitan establecer una comparacion rigurosa. Como referencia estructural, un adaptador LoRA r16 sobre un base de 1,5B es comparable en formato a otros adaptadores PEFT publicados en el Hub, pero sin metricas no es posible contrastar rendimiento.

## Limitaciones y advertencias

- El modelo base figura como `UNKNOWN` en el YAML y su origen es una ruta local del volumen de entrenamiento, no un identificador de Hugging Face; la reproducibilidad completa no esta garantizada.
- La perdida de entrenamiento apenas disminuyo (ratio 0,95 en 200 pasos), lo que sugiere un ajuste insuficiente o datos poco informativos.
- El autor declara explicitamente que no se hacen afirmaciones de calidad.
- El modelo esta "gated and unpromoted" segun la nota del registro de nombres, con una condicion de abstencion restringida sin resolver.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No hay datos de contexto maximo, tokenizador ni arquitectura del base, lo que impide planificar despliegues en produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero las obligaciones de licencia del modelo base (desconocido) podrian aplicar adicionalmente.
- El artefacto es un adaptador, no un modelo autonomo; requiere el base para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1/blob/0c6bb7c18f8234b3dd6063ce5f6cb38e4a3376a1/model_receipt.json
- Modelo base referenciado: SZLHOLDINGS/SZL-Khipu-1.5B (identificador mencionado en metadatos; no se ha verificado su disponibilidad publica)
