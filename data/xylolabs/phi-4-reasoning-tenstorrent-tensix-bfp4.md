# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-reasoning, un transformer denso de 14.700 millones de parametros especializado en razonamiento, adaptada por Xylolabs para ejecutarse sobre aceleradores Tensix de Tenstorrent. El modelo base resuelve tareas de razonamiento multi-paso, matematicas y codigo mediante un modo de pensamiento explicito que genera un bloque de razonamiento antes de la respuesta final.

La aportacion de esta version no es el modelo en si, sino el formato de pesos: un esquema de cuantizacion en coma flotante por bloques (block floating point, BFP) que emplea bfloat4_b en las capas MLP y bfloat8_b en la atencion, manteniendo el resto en bf16. El resultado ocupa 11,034 GB empaquetado frente a los aproximadamente 29,3 GB del repositorio completo, con una divergencia media de KL de 0,015808 respecto a bf16 medida sobre 14.528 posiciones de texto en ingles y coreano.

Es relevante para quienes despliegan inferencia en hardware no-GPU: los formatos bfloat4_b y bfloat8_b son nativos de la pila tt-metal/ttnn de Tenstorrent, de modo que los pesos se cargan directamente en la NPU sin conversion adicional. La licencia MIT del modelo base se preserva, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-4-reasoning), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto de tensores) |
| Idiomas soportados | en (ingles; la evaluacion KL incluye tambien texto en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4, afinado especificamente para razonamiento. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion de esta version es el pipeline de cuantizacion de Xylolabs (tensix-bfp-gptq v0.1.0): aplica GPTQ para producir pesos en formatos block floating point, que agrupan valores en bloques con un exponente compartido y mantienen la mantisa en 4 u 8 bits. La asignacion es selectiva: las matrices de las capas MLP usan bfloat4_b (mayor compresion, menor sensibilidad), mientras que la atencion conserva bfloat8_b para preservar calidad. Los tensores restantes permanecen en bf16. El repositorio incluye las herramientas pack_tensix.py y verify_grid.py para empaquetar las matrices y verificar la ida y vuelta de valores contra la NPU.

## Capacidades

- Generacion de texto con modo de razonamiento: el modelo emite un bloque de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento matematico multi-paso y resolucion de problemas.
- Generacion y comprension de codigo.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Generacion con muestreo configurable (temperature, top_k, top_p) y hasta 4096 tokens nuevos en el ejemplo de la model card.
- Ejecucion nativa en NPU Tensix mediante ttnn, con carga directa de tensores en formatos bfloat4_b y bfloat8_b.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible (el pipeline declarado es text-generation).
- Capacidades de agente autonomo: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso mostrando el bloque de razonamiento, util en herramientas educativas o de verificacion de calculos donde interesa auditar el proceso intermedio.
- Despliegue en aceleradores Tenstorrent: al estar en formatos nativos bfloat4_b y bfloat8_b, se carga directamente en NPUs Tensix mediante ttnn, lo que permite servir inferencia sin GPU en entornos con hardware Tenstorrent.
- Generacion de codigo en pipelines internos: el modelo base esta afinado para codigo y el formato cuantizado reduce el peso en memoria, adecuado para entornos de desarrollo con recursos limitados.
- Prototipado de razonamiento con presupuesto de memoria reducido: los 11,034 GB empaquetados frente a los 29,3 GB del repositorio completo permiten ejecutar el modelo en configuraciones con menos memoria.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts de empaquetado y verificacion que sirven para validar la fidelidad numerica de la cuantizacion BFP frente a bf16.
- Investigacion en eficiencia de inferencia: la metrica de divergencia KL (0,015808 sobre 14.528 posiciones) permite comparar el impacto de la cuantizacion selectiva por capas en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

La model card solo publica la metrica de divergencia respecto a bf16, no resultados de tareas estandar.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4) | 11,034 GB |
| Divergencia media KL a BF16 | 0,015808 |
| Corpus de evaluacion KL | 14.528 posiciones de WikiText-2 test y Wikipedia en coreano |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 11,034 GB para la carpeta bfp4/ empaquetada; el repositorio completo ocupa 29,3 GB.
- Hardware objetivo: NPUs Tensix de Tenstorrent, con la pila tt-metal, ttnn y tt-forge.
- VRAM estimada en GPU: no disponible; la model card no documenta ejecucion en GPU con estos pesos cuantizados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato esta pensado para Tensix, no para CUDA.
- Opciones de despliegue: ttnn (carga directa de tensores con ttnn.as_tensor y memoria DRAM), ademas de carga en transformers con dtype bfloat16 y device_map="auto" segun el ejemplo de la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix-BFP4 | 14,66 B | no disponible | BFP4/BFP8 selectiva | MIT | Hugging Face (154 descargas) |
| microsoft/Phi-4-reasoning (base) | 14,66 B | no disponible | bf16 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 14,66 B | no disponible | 4-8 bits | MIT | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia version cuantizada, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas comparables.

## Limitaciones y advertencias

- El modelo esta orientado principalmente al ingles; la evaluacion KL incluye coreano, pero no se documenta soporte oficial en castellano.
- La cuantizacion introduce una divergencia media de KL de 0,015808 respecto a bf16, lo que implica cierta perdida de fidelidad en la generacion.
- Riesgo de alucinacion inherente al modelo base; el bloque de razonamiento no garantiza la correccion de la respuesta final.
- La licencia MIT se hereda del modelo base, pero las herramientas pack_tensix.py y verify_grid.py estan bajo Apache-2.0, con condiciones distintas.
- Los pesos estan optimizados para hardware Tensix; su uso en GPU no esta documentado y puede requerir conversion manual.
- No se dispone de informacion sobre sesgos, longitud de contexto ni comportamiento en produccion.
- El repositorio tiene solo 154 descargas y ningun like, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
