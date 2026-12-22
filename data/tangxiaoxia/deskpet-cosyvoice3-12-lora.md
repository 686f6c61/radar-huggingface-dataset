# tangxiaoxia/Deskpet-CosyVoice3-12-LoRA

## Resumen

Deskpet-CosyVoice3-12-LoRA es un conjunto de 12 adaptadores LoRA para síntesis de voz (text-to-speech) en chino mandarín, publicados por el usuario tangxiaoxia. Cada adaptador corresponde a una voz o "personaje" distinto (denominados operadores en la model card) destinado a un proyecto de mascota de escritorio y sala de reuniones 3D. Los adaptadores se aplican sobre el modelo base Lourdle/Fun-CosyVoice3-0.5B-2512-GGUF, una variante cuantizada en GGUF Q8_0 del modelo CosyVoice3 de 0,5B parámetros.

El repositorio contiene únicamente los pesos LoRA (formato safetensors), no el modelo base ni código ejecutable. Cada archivo LoRA incluye 96 proyecciones del modelo de lenguaje y 89 proyecciones del modelo acústico, con un total de 5.063.936 parámetros en FP32 por adaptador. El proyecto está orientado a uso no comercial en un contexto de fan project, con advertencias explícitas sobre derechos de voz y marca.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con documentación exclusivamente en chino. Resulta útil como ejemplo de flujo de trabajo LoRA sobre modelos TTS cuantizados en GGUF, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre CosyVoice3 (modelo TTS con modelo de lenguaje y modelo acústico/flow) |
| Parametros totales | 5.063.936 por adaptador LoRA (FP32); el modelo base tiene 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en safetensors FP32; modelo base en GGUF Q8_0 |
| Idiomas soportados | zh (chino mandarín) |
| Licencia | no disponible (la model card indica uso no comercial para fan project) |
| Formato de pesos | safetensors (adaptadores LoRA); GGUF Q8_0 (modelo base) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango efectivo máximo 16 y alpha 16 (escala 1), aplicados sobre 96 proyecciones del modelo de lenguaje y 89 proyecciones del modelo acústico (flow) del modelo base CosyVoice3-2512 en GGUF Q8_0. Cada proyección tiene un par de matrices A (forma [16, in]) y B (forma [out, 16]). La configuración final se fijó mediante interpolación de pesos iguales seleccionada por escucha ciega.

El proceso de inferencia indicado por el autor consiste en descomprimir la proyección objetivo, calcular B @ A en FP32, sumar el resultado a la proyección y volver a cuantizar a Q8_0. Para reproducir la precisión de las pruebas, la suma a lo largo de la dimensión de rango debe hacerse en grupos de 8 elementos con acumulación secuencial dentro de cada grupo y luego sumar las dos sumas parciales. No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens, ni si se empleó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en chino mandarín con 12 voces diferenciadas.
- Salida de audio a 24 kHz en mono.
- Soporte de salida en streaming (PCM), verificado por el autor en dos frases por personaje.
- Aplicación como adaptador LoRA sobre un modelo base GGUF Q8_0, lo que permite cambiar de voz sin recargar el modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del chino.

## Casos de uso

- Mascota de escritorio con voz: integración de los adaptadores en una aplicación de escritorio para que el personaje responda con una voz coherente con su identidad, aprovechando que el modelo base de 0,5B cabe en equipos modestos.
- Sala de reuniones 3D o avatar interactivo: asignación de una voz distinta a cada personaje del entorno virtual, con conmutación de LoRA en tiempo de ejecución sobre el mismo modelo base.
- Prototipado de experiencias de voz en fan projects: generación de diálogos para proyectos no comerciales con advertencia de voz sintética, tal como exige la model card.
- Evaluación de flujos LoRA sobre TTS cuantizado: uso del repositorio como referencia técnica para aplicar adaptadores de rango 16 sobre proyecciones de un modelo CosyVoice3 en GGUF.
- Generación de audio para vídeos o demos de bajo presupuesto: síntesis de locuciones en chino con voces personalizadas sin necesidad de GPU de gran memoria.
- Investigación sobre personalización de voces con pocos parámetros: análisis de cómo 5 millones de parámetros LoRA modifican 185 proyecciones de un modelo TTS de 0,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,5B en GGUF Q8_0, por lo que se espera un consumo bajo (del orden de 1-2 GB), aunque el dato no está confirmado en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, pero no confirmado por el autor.
- Opciones de despliegue: el autor indica que el formato está pensado para un runtime GGUF específico de CosyVoice3; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deskpet-CosyVoice3-12-LoRA | 5,06M LoRA sobre base 0,5B | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| Lourdle/Fun-CosyVoice3-0.5B-2512-GGUF (base) | 0,5B | no disponible | sin benchmarks | no disponible | Hugging Face |
| CosyVoice3 (modelo original) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: la model card restringe el uso a proyectos de fan no comerciales, lo que impide asumir uso comercial sin aclaración del autor.
- Solo chino mandarín: no hay soporte documentado para otros idiomas.
- Calidad de voz: el autor advierte de posibles problemas con polifonía de caracteres chinos, nombres propios, erhua coloquial y emociones intensas, que pueden requerir revisión humana.
- Artefactos de audio: pueden aparecer ruidos de respiración adicionales, omisiones de palabras y pausas inestables.
- Riesgo de suplantación: al tratarse de voces de personajes, la model card exige indicar que la voz es sintética y respetar los derechos de voz e identidad.
- Dependencia del runtime: el formato LoRA está diseñado para un runtime GGUF concreto y requiere el procedimiento de cuantización descrito; no es portable a otros frameworks sin adaptación.
- Sin datos de entrenamiento ni evaluación pública: no hay información sobre el dataset, el proceso de entrenamiento ni métricas objetivas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tangxiaoxia/Deskpet-CosyVoice3-12-LoRA
- Modelo base: https://huggingface.co/Lourdle/Fun-CosyVoice3-0.5B-2512-GGUF
- GGUF Q8_0 del modelo base: https://huggingface.co/Lourdle/Fun-CosyVoice3-0.5B-2512-GGUF/blob/ab01740bbbfcc059fd748163787554f7c8977e64/CosyVoice3-2512_Q8_0.gguf
- Adaptadores LoRA (ejemplos): https://huggingface.co/tangxiaoxia/Deskpet-CosyVoice3-12-LoRA/resolve/main/minghe.safetensors , https://huggingface.co/tangxiaoxia/Deskpet-CosyVoice3-12-LoRA/resolve/main/pelica.safetensors
