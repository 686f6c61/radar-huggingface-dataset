# Yannkomenan/yoelsa-finance-lora-v1

## Resumen

Yoelsa Finance AI es una familia experimental de adaptadores LoRA para generacion de texto especializada en contabilidad, auditoria y finanzas, desarrollada por EYNOWA bajo el identificador de Hugging Face `Yannkomenan/yoelsa-finance-lora-v1`. El adaptador raiz (V1) se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, mientras que la serie V4 parte de la linea `Qwen/Qwen3-8B`. El repositorio conserva tanto el adaptador original como checkpoints sucesivos de entrenamiento, incluyendo un candidato V4.6 de 175 MB de pesos LoRA.

El modelo no introduce una arquitectura nueva: hereda el transformer decoder-only denso de 7B parametros de Qwen2.5-7B-Instruct en su version V1, y el de 8B de Qwen3-8B en la serie V4. El valor anadido reside en el ajuste supervisado (SFT) con datos del dominio contable y financiero, orientado a tareas como explicacion de asientos contables, referencias normativas y asistencia en auditoria.

Es relevante ahora como ejemplo de especializacion vertical mediante PEFT sobre modelos abiertos de tamano medio, pero conviene tratarlo con cautela: el autor declara explicitamente que el modelo es experimental, que no reclama superioridad en benchmarks y que los pesos V4.6 no son reproducibles de forma autonoma porque su adaptador referencia una ruta de entrenamiento local sobre un checkpoint intermedio fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada del modelo base Qwen) con adaptador LoRA (PEFT) |
| Parametros totales | 7B (V1, sobre Qwen2.5-7B-Instruct); 8B (serie V4, sobre Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (depende del modelo base: Qwen2.5-7B-Instruct soporta hasta 32 768 tokens en su configuracion estandar, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (no declarados; se heredan los del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); repo de 95,9 GB por acumulacion de checkpoints |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con TRL y PEFT sobre modelos Qwen. La V1 parte de Qwen2.5-7B-Instruct y se distribuye como adaptador aplicable directamente al modelo base publico. La serie V4 se construye sobre Qwen3-8B y su ultimo candidato, V4.6 (fechado el 2026-12-09), pesa 175 MB en pesos LoRA.

Una advertencia tecnica critica del autor: V4.6 fue entrenado sobre un checkpoint intermedio fusionado, y su configuracion de adaptador referencia una ruta de entrenamiento local. Por tanto, no debe aplicarse directamente sobre un Qwen3-8B original asumiendo resultados equivalentes; se requiere una release reproducible de los pesos padre exactos o un checkpoint fusionado verificado para inferencia autonoma de V4.6. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El entrenamiento se realizo mediante trabajos de Hugging Face (tag `hf_jobs`).

## Capacidades

- Generacion de texto conversacional en el dominio contable y financiero (asientos contables, explicaciones de partidas, referencias normativas).
- Asistencia en tareas de auditoria y contabilidad descritas en la model card.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template` del modelo base).
- Generacion determinista con `do_sample=False` en el ejemplo de uso proporcionado.
- Capacidades generales heredadas del modelo base Qwen (razonamiento, codigo, matematicas, multilingueismo), si bien no estan validadas ni documentadas para este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Explicacion de asientos contables: el modelo puede generar la explicacion de un registro como el pago parcial de un cliente, tal y como demuestra el ejemplo de la model card, usando la plantilla de chat de Qwen2.5-7B-Instruct.
- Formacion y educacion contable: sirve como asistente para practicar la interpretacion de partidas y la logica de la partida doble, con la advertencia de que las salidas deben verificarse contra la normativa aplicable.
- Borradores de documentacion de auditoria: puede redactar explicaciones y resumenes de procedimientos que un auditor revise y valide posteriormente.
- Prototipado de asistentes financieros internos: al ser un adaptador LoRA ligero (frente al modelo base completo), permite experimentar con despliegue sobre infraestructura existente que ya sirva Qwen2.5-7B-Instruct.
- Investigacion en especializacion vertical con PEFT: util como referencia metodologica para estudiar el ajuste SFT de modelos abiertos en dominios regulados.
- Evaluacion comparativa de adaptadores: el repositorio conserva varios checkpoints, lo que permite comparar el adaptador raiz V1 con los candidatos de la serie V4 en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama superioridad en benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion del modelo base. Para Qwen2.5-7B-Instruct en FP16 se estiman aproximadamente 14-16 GB; en cuantizaciones de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones generales del modelo base, no publicadas para este adaptador.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 o 8 bits; GPUs consumer de 8-12 GB para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, mediante cuantizacion del modelo base (por ejemplo, en RTX 3060 12 GB, RTX 4070 o superiores).
- Opciones de despliegue: Transformers + PEFT (metodo documentado por el autor), y potencialmente vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y cuantizar, aunque no esta documentado para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yoelsa Finance LoRA V1 | 7B (base) + adaptador | Depende del base (no confirmado) | Contabilidad, auditoria, finanzas | Apache-2.0 | Hugging Face, adaptador PEFT |
| Qwen2.5-7B-Instruct | 7B | 32 768 tokens (estandar) | Generalista | Apache-2.0 | Hugging Face, pesos completos |
| Qwen3-8B | 8B | no disponible | Generalista | Apache-2.0 | Hugging Face, pesos completos |
| Alternativas financieras especializadas de 7-8B | no disponible | no disponible | Finanzas | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo para Yoelsa frente a modelos financieros especializados de tamano similar.

## Limitaciones y advertencias

- Modelo experimental: el autor lo declara explicitamente como experimental y no recomienda asumir resultados equivalentes a los del modelo base.
- Riesgo de alucinacion elevado en el dominio: las salidas pueden ser incorrectas, incluyendo asientos contables, calculos y referencias regulatorias; deben verificarse contra la normativa aplicable y el juicio de un profesional cualificado.
- No sustituye el asesoramiento profesional: la model card lo indica de forma explicita.
- V4.6 no es autonomamente reproducible: su adaptador referencia una ruta de entrenamiento local sobre un checkpoint intermedio fusionado; se necesita una release verificada de los pesos padre.
- Idiomas no declarados: no se especifican los idiomas soportados; se heredan del modelo base sin validacion documentada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Privacidad: el autor pide no enviar informacion confidencial de clientes, datos personales ni materiales propietarios a la pestana Community.
- Uso comercial: la licencia Apache-2.0 lo permite para los artefactos liberados, sujeto a los avisos de los modelos Qwen subyacentes y derechos de terceros; los pesos publicos no implican que todos los datasets de entrenamiento o componentes privados esten publicados.
- Tamano del repositorio: 95,9 GB por acumulacion de checkpoints, lo que complica la descarga selectiva y el versionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yannkomenan/yoelsa-finance-lora-v1
- Candidato V4.6: https://huggingface.co/Yannkomenan/yoelsa-finance-lora-v1/tree/main/v4.6-candidate/2026-12-09/adapter
- Modelo base V1: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base serie V4: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
