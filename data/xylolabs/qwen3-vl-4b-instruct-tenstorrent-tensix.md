# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una cuantizacion del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole con nucleos Tensix). El trabajo lo firma Xylolabs, que publica los pesos empaquetados en formato BFP4 (bfloat4 para las capas MLP, bfloat8 para la atencion y bf16 para el resto) y una herramienta propia, tensix-runner, para cargarlos y ejecutarlos.

El modelo base es un vision-language model denso de 4.000 millones de parametros con contexto nativo de 256.000 tokens ampliable a 1 millon, orientado a comprension de imagen y video, OCR multilingue, razonamiento espacial y uso como agente visual sobre interfaces graficas. Esta variante no anade capacidades nuevas: su proposito es hacer viable la inferencia de un VLM de ese tamano en hardware Tenstorrent con una perdida de fidelidad respecto a bf16 medida en una divergencia KL media de 0,0284.

Es relevante ahora porque el ecosistema de pesos para NPUs alternativas a GPU sigue siendo escaso, y este repositorio ofrece un artefacto listo para cargar en Tensix con licencia Apache 2.0, ademas de una ruta de desempaquetado a bf16 para quien quiera inspeccionar o reutilizar los pesos en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), base Qwen3-VL con Interleaved-MRoPE y DeepStack |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M (modelo base) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; empaquetado como tiles Tensix |
| Idiomas soportados | en, ko (declarados en el repo); el modelo base soporta OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct: un transformer denso con torre de vision acoplada, que incorpora Interleaved-MRoPE (asignacion de frecuencias completas sobre tiempo, anchura y altura para razonamiento de video de horizonte largo) y DeepStack para fusionar caracteristicas visuales a multiples niveles de profundidad. El modelo base fue entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento multimodal a gran escala, ajuste supervisado y optimizacion de preferencias; la model card upstream no detalla el numero exacto de tokens ni la composicion del dataset.

Esta variante concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento tipo GPTQ sobre los pesos y los reorganiza en el formato de tiles que consumen los nucleos Tensix. La innovacion tecnica del repositorio es el esquema de precision mixta BFP (block floating point) combinado con GPTQ, que mantiene la atencion en bfloat8 y el MLP en bfloat4 para reducir el peso empaquetado a 4,136 GB con una divergencia KL media de 0,0284 frente a bf16. El paquete incluye utilidades para desempaquetar a un checkpoint bf16 utilizable en Transformers.

## Capacidades

- Generacion de texto y comprension lectora equiparable a LLM puros segun el autor del modelo base.
- Comprension de imagen: reconocimiento de objetos, escenas, productos, personajes, flora y fauna.
- OCR en 32 idiomas, robusto ante baja iluminacion, desenfoque, inclinacion y caracteres raros o antiguos.
- Comprension de video de larga duracion con indexacion a nivel de segundo.
- Razonamiento espacial 2D y 3D, con grounding de posiciones, puntos de vista y oclusiones.
- Agente visual: interpretacion de interfaces de PC y movil, reconocimiento de elementos y ejecucion de tareas.
- Generacion de codigo visual (Draw.io, HTML, CSS, JS) a partir de imagenes o video.
- Razonamiento STEM y matematicas con analisis causal.
- Soporte de tool calling y flujos de razonamiento multi-paso (heredado del modelo base).
- Capacidades multilingues limitadas en esta ficha a ingles y coreano segun los metadatos; el OCR cubre mas idiomas.

## Casos de uso

- Digitalizacion de documentos con OCR multilingue: el modelo procesa imagenes de documentos degradados o inclinados y extrae texto estructurado, aprovechando el soporte de 32 idiomas de OCR del modelo base.
- Automatizacion de tareas sobre interfaces graficas: como agente visual, identifica botones, campos y menus en capturas de pantalla y decide la siguiente accion, adecuado para RPA asistido por IA.
- Analisis de video de vigilancia o industrial: con contexto de 256K tokens puede procesar horas de video con indexacion temporal, util para resumen de incidencias o busqueda de eventos concretos.
- Asistencia en entornos de borde con NPU Tenstorrent: despliegue en Wormhole o Blackhole para inferencia local de un VLM de 4B sin depender de GPU, por ejemplo en estaciones de inspeccion visual.
- Generacion de prototipos de interfaz a partir de bocetos: convierte imagenes de mockups en HTML/CSS/JS, util en equipos de diseno que iteran rapido.
- Razonamiento sobre diagramas tecnicos y graficos: interpreta esquemas, tablas y figuras en articulos cientificos para responder preguntas con base visual.
- Moderacion de contenido multimodal: clasifica imagenes y texto combinados en pipelines de revision, con la ventaja de ejecutarse en hardware de bajo consumo energetico.

## Benchmarks y rendimiento

La model card solo publica la fidelidad de la cuantizacion respecto a bf16, no resultados de tareas estandar.

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0284 |
| Tamano empaquetado | 4,136 GB |
| Divergencia KL de la version anterior (mezcla MLP previa) | 0,0423 |
| Tamano de la version anterior | 2,82 a 3,29 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, MMMU, DocVQA) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con nucleos Tensix; no esta pensado para GPU convencional en su formato empaquetado.
- VRAM: no aplica; el consumo es de memoria del dispositivo Tensix. El paquete ocupa 4,136 GB, por lo que requiere al menos esa capacidad en el acelerador.
- GPU consumer: no es la via de despliegue prevista. Para usar en GPU habria que desempaquetar a bf16 (aproximadamente 8 GB en bf16 para 4B parametros) y cargar en Transformers.
- Software de despliegue: tensix-runner (version e4361257 o posterior) para ejecucion nativa; tensix-bfp-gptq para desempaquetar; Transformers tras la conversion a bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | 4B | 256K (1M ampliable) | Apache 2.0 | NPU Tenstorrent Tensix | Cuantizado BFP4, KL 0,0284 a bf16 |
| Qwen/Qwen3-VL-4B-Instruct | 4B | 256K (1M ampliable) | Apache 2.0 | GPU/CPU | Modelo base en bf16, referencia de calidad |
| Qwen2.5-VL-3B-Instruct | 3B | 128K | Apache 2.0 | GPU/CPU | Generacion anterior, sin las mejoras de grounding 3D ni OCR de 32 idiomas |
| InternVL2.5-4B | 4B | 32K a 96K segun variante | MIT | GPU/CPU | Alternativa multimodal de tamano similar, contexto menor |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion medible (KL 0,0284 frente a bf16); tareas sensibles a precision, como OCR de caracteres raros o matematicas finas, pueden verse afectadas.
- El formato empaquetado solo es utilizable con tensix-runner; fuera de ese ecosistema hay que desempaquetar a bf16, lo que elimina la ventaja de tamano.
- Los metadatos declaran solo ingles y coreano como idiomas soportados, aunque el modelo base cubre mas; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los VLM, especialmente en descripcion de imagenes ambiguas o de baja calidad.
- Sesgos heredados del corpus de preentrenamiento del modelo base, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE del repositorio por si hay condiciones adicionales sobre los cambios.
- Requiere una version concreta de tensix-runner (e4361257 o posterior); versiones anteriores no cargaran los pesos.
- El repositorio tiene 100 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Chat de Qwen: https://chat.qwenlm.ai/
- Paper de Qwen3-VL: https://arxiv.org/abs/2505.09388
- Paper de Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper de Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper de Qwen-VL: https://arxiv.org/abs/2308.12966
