# trymirai/Qwen4-35B-A3B-M

## Resumen

Qwen4-35B-A3B-M es una cuantización de precisión media del modelo multimodal Qwen4-35B-A3B, desarrollada por Mirai Labs (usuario trymirai en Hugging Face). El modelo base, obra del equipo Qwen de Alibaba, es un transformer de tipo mixture-of-experts (MoE) con capacidades de entrada imagen-texto a salida de texto, y esta cuantización está pensada especificamente para inferencia local eficiente en silicio de Apple mediante el runtime propietario Uzu.

La relevancia de esta ficha radica en que ofrece una via para ejecutar un modelo MoE de gran tamano en hardware de consumo Apple, a costa de depender de una libreria no estandar (uzu) cuyo soporte para este checkpoint aun no esta disponible en la version principal actual, segun indica el propio autor. El repositorio pesa 222,5 GB y contiene 30.394.292.650 parametros reales en safetensors, frente a los 35B nominales del nombre.

Se trata de una cuantizacion post-entrenamiento de 4 bits asimetrica con escalas bfloat16 y grupo de 64, con pesos selectos en 8 bits, lo que reduce el peso del modelo manteniendo una fidelidad declarada mediante evaluacion KL frente al modelo FP32. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal imagen-texto, con proyecciones DeltaNet segun la model card |
| Parametros totales | 30.394.292.650 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits asimetrica con escalas bfloat16 y grupo 64; pesos selectos en 8 bits; INT8 simetrico en proyecciones DeltaNet; Hybrid INT8 con Hadamard-32 en proyecciones de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (entrada de imagen y texto). La model card de la cuantizacion menciona proyecciones de entrada y salida DeltaNet, lo que apunta a componentes de atencion lineal o hibridos en la arquitectura original, aunque los detalles completos de la arquitectura deben consultarse en la model card del modelo base.

Esta version concreta no ha sido reentrenada: se trata de una cuantizacion post-entrenamiento. El metodo aplica cuantizacion entera asimetrica de 4 bits con escalas bfloat16 y tamano de grupo 64, con ciertos pesos elevados a 8 bits. Las proyecciones DeltaNet usan INT8 simetrico con grupo 64 y escalas bfloat16; las proyecciones de vision usan Hybrid INT8 con grupo 64 y Hadamard-32 en ambos ejes. Se emplean transformadas de Hadamard aleatorias en bloque diagonal para reducir valores atipicos en activaciones y pesos. Los routers y las compuertas de expertos compartidos se mantienen en BF16, expresados en la base Hadamard-32 de entrada de los expertos. El autor reporta una evaluacion KL frente a FP32, aunque los valores numericos no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de lenguaje natural, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagenes mediante proyecciones de vision cuantizadas en Hybrid INT8.
- Capacidades de codigo y matematicas del modelo base (no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan documentados en esta ficha.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el checkpoint esta disenado para el runtime Uzu y el paquete Homebrew mirai, de modo que un desarrollador puede ejecutar un MoE multimodal de ~30B parametros en un equipo de sobremesa Apple sin GPU dedicada, una vez que el soporte de Uzu este disponible.
- Prototipado de asistentes multimodales en local: permite experimentar con entrada de imagen y texto en un flujo de conversacion sin enviar datos a la nube, util para equipos que trabajan con material sensible.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la calidad de esta cuantizacion de 4 bits frente al modelo base FP32 usando la evaluacion KL reportada y sus propias metricas.
- Desarrollo de aplicaciones de escritorio con privacidad por diseno: al ejecutarse en el propio dispositivo, el modelo encaja en herramientas de analisis de documentos o imagenes donde la confidencialidad es requisito.
- Pruebas de pipelines de vision-lenguaje en CI: sirve como checkpoint ligero para validar integraciones de image-text-to-text antes de pasar a versiones de mayor precision.
- Investigacion sobre arquitecturas MoE hibridas: al exponer proyecciones DeltaNet y routers en BF16, el checkpoint permite inspeccionar el comportamiento de estos componentes en un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia una grafica de KL reportado frente a FP32 en funcion del tamano del modelo, sin cifras numericas en el texto.

## Requisitos de hardware

- VRAM/espacio estimado: el repositorio ocupa 222,5 GB, aunque el checkpoint cuantizado de 4 bits con pesos selectos en 8 bits sugiere una huella en memoria sustancialmente menor en tiempo de ejecucion; el autor no publica cifras exactas.
- GPU recomendadas: el modelo esta orientado a Apple silicon mediante el runtime Uzu; no se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no confirmada; el enfasis del autor es la ejecucion local en Mac, no en tarjetas graficas dedicadas.
- Opciones de despliegue: Uzu (libreria uzu) y el paquete Homebrew mirai en macOS; la model card indica que la version principal actual de Uzu aun no soporta este modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M (este) | 30,39B reales | no disponible | Apache 2.0 | safetensors (uzu) | Cuantizacion 4/8 bits para Apple silicon |
| Qwen4-35B-A3B (base) | 35B nominales | no disponible | Apache 2.0 | safetensors | Modelo original en precision completa; referencia de calidad |
| Otras cuantizaciones del base | no disponible | no disponible | Apache 2.0 | no disponible | No se dispone de datos de alternativas en la informacion |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria dentro de los datos proporcionados.

## Limitaciones y advertencias

- El soporte en la version principal actual de Uzu no esta disponible; el autor indica que llegara "pronto", por lo que el modelo no es utilizable de inmediato con el runtime estandar.
- Dependencia de una libreria propietaria y no estandar (uzu), lo que limita la portabilidad frente a formatos como GGUF o safetensors convencionales.
- La cuantizacion de 4 bits introduce perdida de calidad respecto al modelo FP32; el autor reporta evaluacion KL pero no publica cifras en el texto disponible.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del runtime Uzu y del paquete mirai pueden imponer restricciones adicionales no cubiertas por la licencia del modelo.
- El nombre comercial (35B-A3B) no coincide con el recuento real de parametros en safetensors (30,39B), lo que puede inducir a error al dimensionar hardware.
- No hay garantias de soporte a largo plazo por parte de un autor con 402 descargas y 3 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Documentacion de Uzu: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
