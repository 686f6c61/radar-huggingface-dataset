# OpenMed/Qwen3.5-2B-MedVL-MLX-4bit

## Resumen

OpenMed/Qwen3.5-2B-MedVL-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal medico OpenMed/Qwen3.5-2B-MedVL, un fine-tuning de Qwen/Qwen3.5-2B (Alibaba, Apache-2.0) orientado a respuesta visual a preguntas (VQA) sobre imagenes medicas, en particular radiologia. Lo publica OpenMed, un proyecto que mantiene mas de 2.300 modelos abiertos para texto clinico y biomedico, y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria mlx-vlm.

El modelo recibe una imagen y una pregunta en ingles y devuelve una respuesta corta, de una o dos palabras. Su utilidad practica es que permite llevar un VQA medico de 2B parametros a un portatil o Mac sin GPU dedicada, con una perdida de precision minima frente al modelo completo en BF16: segun la model card, acierta 292 de 355 preguntas si/no de SLAKE (frente a 295 del modelo completo) y 190 de 251 de VQA-RAD (frente a 191).

Es relevante ahora porque demuestra que la cuantizacion agresiva (4 bits) en el formato MLX conserva casi todo el rendimiento del modelo original en una tarea clinica concreta, lo que abarata la experimentacion local en investigacion medica. No obstante, el propio autor advierte de que no es un dispositivo medico ni sirve para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal image-text-to-text derivado de Qwen3.5-2B) |
| Parametros totales | 2B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (existe tambien version MLX 8-bit y GGUF Q8_0 / Q4_K_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`, 1,72 GB; repo de 1,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen3.5-2B ni la del fine-tuning MedVL; solo indica que es un modelo image-text-to-text derivado de Qwen/Qwen3.5-2B de Alibaba (Apache-2.0) y ajustado por OpenMed para VQA medica. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: los pesos se generaron con `python -m mlx_vlm.convert --hf-path OpenMed/Qwen3.5-2B-MedVL -q --q-bits 4` usando mlx-vlm 0.8.4, a partir del checkpoint publico en la revision `3444e54c`. Los archivos subidos son la salida directa de esa conversion, y las evaluaciones reportadas se ejecutaron cargando exactamente esos pesos desde este repositorio.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas, con enfasis en radiologia.
- Generacion de respuestas cortas en ingles (una o dos palabras), optimizada para preguntas de tipo si/no.
- Entrada de una imagen y una pregunta en texto; salida textual breve.
- Capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni otras modalidades.
- Soporte multilingue limitado al ingles segun la metadata del modelo.

## Casos de uso

- Investigacion en VQA medica: el modelo permite reproducir experimentos sobre conjuntos publicos como VQA-RAD o SLAKE en un Mac, sin necesidad de GPU de datacenter, gracias a sus pesos de 4 bits y 1,72 GB.
- Prototipado de asistentes de lectura de radiografias: un desarrollador puede integrar el modelo en un cuaderno o script local para responder preguntas si/no sobre imagenes de prueba y validar el flujo antes de escalar a modelos mayores.
- Educacion y formacion: sirve para ilustrar a estudiantes de informatica medica como funciona un sistema VQA multimodal y que limitaciones tiene (respuestas de una palabra, sensibilidad a la reformulacion).
- Evaluacion comparativa de cuantizaciones: al existir versiones MLX 8-bit, GGUF Q8_0 y Q4_K_M del mismo modelo, es util para medir el impacto de la cuantizacion en precision sobre tareas clinicas concretas.
- Integracion en pipelines de investigacion con mlx-vlm: la API de `mlx_vlm.generate` permite procesar lotes de imagenes y preguntas de forma programatica, como se muestra en el ejemplo de la model card con el split de test de VQA-RAD.
- Desarrollo de herramientas OpenMed: el modelo se puede combinar con el SDK OpenMed (Apache-2.0) para experimentar con flujos de anonimizacion y NER clinico en local, usando el VQA como componente adicional de inspeccion de imagenes.
- Demostraciones en dispositivos Apple: por su tamano reducido, es adecuado para demos offline en portatiles con chip Apple Silicon donde no hay conectividad ni GPU NVIDIA.

## Benchmarks y rendimiento

La model card reporta una comparacion del propio proceso de cuantizacion frente al modelo completo en BF16, sobre preguntas si/no con decodificacion greedy (`temperature=0.0`) y lectura de la respuesta por su primera palabra. No es un benchmark nuevo, sino una verificacion de la conversion.

| Pesos | SLAKE 355: aciertos | SLAKE: misma respuesta que el modelo completo | VQA-RAD 251: aciertos | VQA-RAD: misma respuesta que el modelo completo |
|---|---:|---:|---:|---:|
| Modelo completo, BF16 (Transformers) | 295 | (el mismo) | 191 | (el mismo) |
| MLX 8-bit | 295 | 351 | 192 | 244 |
| MLX 4-bit | 292 | 336 | 190 | 232 |
| GGUF Q8_0, llama.cpp | no disponible | no disponible | 192 | 246 |
| GGUF Q4_K_M, llama.cpp | no disponible | no disponible | 182 | 231 |

Los conjuntos empleados son SLAKE en ingles (test si/no, CC BY 4.0) y VQA-RAD (test si/no, CC0). Solo se midieron preguntas de tipo si/no; las preguntas abiertas no se compararon.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 1,72 GB en 4 bits; el consumo real de memoria no se especifica en la informacion disponible, pero el modelo esta disenado para ejecutarse en memoria unificada de Apple Silicon.
- GPU recomendadas: no se indica ninguna GPU NVIDIA; el formato MLX esta orientado a chips Apple (M1, M2, M3, M4 y posteriores).
- Cabe en hardware de consumo: si, en equipos Apple Silicon con al menos unos pocos GB de memoria unificada disponibles, dado el tamano del checkpoint.
- Opciones de despliegue: mlx-vlm (libreria declarada, version 0.8.4 usada en las pruebas) y, para las variantes GGUF del mismo modelo, llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que se ejecuto con decodificacion greedy y `max_tokens=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-MedVL-MLX-4bit | 2B (sin verificar) | no disponible | SLAKE 292/355, VQA-RAD 190/251 | Apache-2.0 | Hugging Face, formato MLX |
| OpenMed/Qwen3.5-2B-MedVL-MLX-8bit | 2B (sin verificar) | no disponible | SLAKE 295/355, VQA-RAD 192/251 | Apache-2.0 | Hugging Face, formato MLX |
| OpenMed/Qwen3.5-2B-MedVL (BF16) | 2B (sin verificar) | no disponible | SLAKE 295/355, VQA-RAD 191/251 | Apache-2.0 | Hugging Face, Transformers |
| OpenMed/Qwen3.5-2B-MedVL-GGUF (Q8_0 / Q4_K_M) | 2B (sin verificar) | no disponible | VQA-RAD 192/251 (Q8_0), 182/251 (Q4_K_M) | Apache-2.0 | Hugging Face, llama.cpp |

No se dispone de datos de otros modelos VQA medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico y no debe usarse para diagnostico; las respuestas estan pensadas para que las revise un profesional cualificado.
- Responde en una o dos palabras y puede cambiar de respuesta si se reformula la pregunta; conviene preguntar de varias formas antes de confiar en el resultado.
- Solo se midieron preguntas de tipo si/no; el comportamiento en preguntas abiertas no se ha comparado con el modelo completo.
- El modelo solo admite ingles segun su metadata.
- La cuantizacion a 4 bits introduce pequenas perdidas frente al BF16 (3 aciertos menos en SLAKE y 1 en VQA-RAD en las pruebas reportadas).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- La licencia Apache-2.0 permite uso comercial, pero la advertencia de uso clinico sigue aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-MLX-4bit
- Modelo base: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Version MLX 8-bit: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-MLX-8bit
- Version GGUF: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-GGUF
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- mlx-vlm en GitHub: https://github.com/Blaizzy/mlx-vlm
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
