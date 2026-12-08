# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una version cuantizada del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs y optimizada para su ejecucion sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la libreria ttnn. El modelo conserva la arquitectura y los pesos del Phi-4-reasoning-plus original, pero reorganiza y comprime determinadas matrices en formatos de bloque de coma flotante (block floating point) propios del hardware Tensix: bfloat4_b para las capas MLP y bfloat8_b para las capas de atencion, dejando el resto de pesos en bf16.

El objetivo es permitir el despliegue del modelo de razonamiento de Microsoft en NPUs de Tenstorrent, un hardware alternativo a las GPU tradicionales que busca mayor eficiencia energetica y densidad de computo en inferencia. El paquete empaquetado ocupa 11,03 GB, frente a los aproximadamente 29,3 GB del repositorio completo, lo que reduce de forma notable los requisitos de memoria del acelerador.

La relevancia actual del modelo radica en que demuestra un flujo completo de cuantizacion post-entrenamiento (GPTQ) orientado a un backend de hardware especifico, con verificacion de fidelidad numerica frente al modelo en BF16 (KL medio de 0,0212 sobre 14.528 posiciones). Esta pensado para equipos que ya trabajan con Tenstorrent o que evaluan alternativas de inferencia fuera del ecosistema NVIDIA, y mantiene la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-reasoning-plus), pesos cuantizados para Tensix |
| Parametros totales | no disponible (el modelo base Phi-4-reasoning-plus tiene 14.700 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; esquema block floating point con GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta bfp4/), con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Phi-4-reasoning-plus de Microsoft, un transformer decoder-only disenado para razonamiento de cadena larga y que genera un bloque de pensamiento antes de la respuesta final. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento basada en GPTQ con esquema de bloque (tensix-bfp-gptq v0.1.0) para adaptar los pesos a los formatos nativos de la NPU Tensix. Las capas MLP se comprimen a bfloat4_b y las de atencion a bfloat8_b, mientras que el resto de tensores permanece en bf16.

La innovacion principal es la fidelidad del empaquetado: el proceso de cuantizacion se valida con una metrica de divergencia KL frente a la referencia BF16 sobre 14.528 posiciones de un conjunto de 16 secuencias en ingles y coreano, obteniendo un valor medio de 0,0212. El repositorio incluye scripts (pack_tensix.py y verify_grid.py) para empaquetar matrices en el dispositivo y verificar el round-trip numerico, lo que facilita la reproducibilidad del pipeline. No se documentan en la informacion disponible detalles sobre el dataset de calibracion, el numero de tokens de entrenamiento original ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto con razonamiento explicito: el modelo escribe un bloque de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento multi-paso y resolucion de problemas complejos, herencia del Phi-4-reasoning-plus.
- Generacion de codigo y matematicas, capacidades propias del modelo base de Microsoft.
- Inferencia en ingles; el modelo declara unicamente el idioma en.
- Compatibilidad con el pipeline text-generation de Hugging Face.
- Ejecucion sobre NPUs Tenstorrent Tensix mediante ttnn, con soporte de empaquetado de matrices en bfloat4_b y bfloat8_b.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision, audio ni modo agente.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: el modelo permite ejecutar Phi-4-reasoning-plus en NPUs Tensix, aprovechando el empaquetado bfloat4_b/bfloat8_b para reducir la huella de memoria a 11,03 GB y liberar capacidad del acelerador.
- Despliegue en entornos con restricciones energeticas: al ejecutarse sobre NPUs en lugar de GPU, encaja en escenarios donde la eficiencia por vatio es critica, como centros de datos con limitaciones de potencia.
- Evaluacion de alternativas a NVIDIA: equipos que comparan backends de inferencia pueden usar este modelo para medir latencia y calidad frente a versiones en GPU con la misma base.
- Prototipado de pipelines de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten reproducir el flujo de empaquetado y validar la fidelidad numerica antes de integrar el modelo en produccion.
- Investigacion sobre cuantizacion block floating point: el modelo sirve como referencia para estudiar el impacto de bfloat4_b en capas MLP y bfloat8_b en atencion sobre la calidad de salida.
- Generacion de codigo y matematicas en ingles: aunque limitado al idioma ingles, el modelo puede emplearse en asistentes de programacion o resolucion de problemas numericos desplegados sobre infraestructura Tenstorrent.
- Validacion de fidelidad en produccion: la metrica KL publicada permite a los equipos fijar umbrales de aceptacion antes de sustituir el modelo BF16 por la version cuantizada.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente la metrica de fidelidad de cuantizacion, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Conjunto de referencia | 16 secuencias en ingles y coreano |
| Tamano empaquetado (bfp4/) | 11,03 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria del acelerador: el paquete bfp4/ ocupa 11,03 GB empaquetado; se requiere una NPU Tenstorrent Tensix con DRAM suficiente para alojar los pesos y los estados de inferencia.
- GPU recomendadas: no aplica; el modelo esta disenado para NPUs Tenstorrent Tensix, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no documentada; el flujo de ejecucion descrito usa ttnn y ttnn.open_device, especifico de Tensix.
- Opciones de despliegue: tt-metal y ttnn (backend oficial), con scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: aunque el ejemplo de codigo de la model card usa transformers con dtype bfloat16 y device_map auto, el proposito del repositorio es la ejecucion en Tensix; el ejemplo con transformers puede no reflejar el rendimiento real del hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix (este) | no disponible (base Phi-4-reasoning-plus) | no disponible | bfloat4_b / bfloat8_b / bf16 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-reasoning-plus | no disponible en la informacion | no disponible | bf16 (original) | MIT | GPU / CPU |
| Versiones GGUF de Phi-4-reasoning-plus | no disponible | no disponible | Q4, Q5, Q8, etc. | MIT | CPU / GPU consumer |
| Versiones AWQ/GPTQ de Phi-4-reasoning-plus | no disponible | no disponible | 4 bits, 8 bits | MIT | GPU NVIDIA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas, aunque el conjunto de calibracion incluya coreano.
- La cuantizacion introduce una divergencia media de KL de 0,0212 frente a BF16, lo que puede degradar la calidad en tareas sensibles.
- El modelo esta atado al hardware Tenstorrent Tensix; no es portable a GPU sin reconvertir los pesos.
- Riesgo de alucinacion inherente al modelo base de Microsoft, no cuantificado en esta ficha.
- Licencia MIT permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios registrados respecto al original.
- Los scripts pack_tensix.py y verify_grid.py se distribuyen bajo Apache 2.0 (CODE_LICENSE), distinta de la licencia MIT de los pesos.
- La fecha de creacion del repositorio (2026-11-13) y las actualizaciones (2026-12-05) deben verificarse antes de citar el modelo en produccion.
- No se documentan sesgos especificos del modelo cuantizado; los sesgos del modelo base no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de codigo tensix-bfp-gptq (v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Fichero BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/LICENSE
