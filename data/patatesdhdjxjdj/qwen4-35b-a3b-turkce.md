# Patatesdhdjxjdj/Qwen4-35B-A3B-Turkce

## Resumen

Qwen4-35B-A3B-Turkce es un ajuste fino en turco del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario Patatesdhdjxjdj con licencia Apache-2.0. El objetivo es corregir los defectos de escritura en turco del modelo original: rotura de palabras, selección errónea de sufijos (el turco es una lengua aglutinante con morfología compleja) e inserción de términos en inglés o chino en mitad del texto.

El ajuste se realizó sobre el paquete NVFP4 de jesdga/Qwen4-35B-A3B-Basalt, un empaquetado de precisión 4 bits para GPUs NVIDIA Blackwell, y se distribuye como archivo único de formato basalt. El modelo conserva la arquitectura MoE del original (35B parámetros totales con 3B activos) y solo se modificaron las capas de atención y unos 700 expertos, mediante adaptadores LoRA escritos directamente sobre los pesos NVFP4, de manera que el tamaño y el diseño del paquete son idénticos al original.

Su relevancia es acotada pero concreta: cubre la necesidad de generación de texto en turco fiable para despliegues en hardware Blackwell de 16 GB, un nicho que el modelo base resolvía con errores morfológicos frecuentes. No existen descargas ni valoraciones registradas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del Qwen4-35B-A3B original; MoE según las etiquetas de la model card) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (precisión 4 bits, formato propietario para NVIDIA Blackwell) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo único, 46,2 GB); sin GGUF ni safetensors disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parámetros totales y 3B activos. El autor no detalla la arquitectura interna ni el contexto nativo en la información disponible; únicamente indica que se modificaron las capas de atención y aproximadamente 700 expertos identificados como los más activos en texto turco.

El método de entrenamiento es un ajuste supervisado anclado al propio modelo: el modelo base generó corpus en turco, se marcaron los fragmentos con errores lingüísticos (sufijos incorrectos, palabras inventadas, contaminación de otros idiomas) mediante diccionarios y modelos auxiliares, y el entrenamiento reasignó probabilidad hacia la opción correcta únicamente en esas posiciones, manteniendo congeladas las probabilidades originales en el resto del texto. No se introdujeron datos externos memorizados. Los adaptadores LoRA resultantes se fusionaron directamente en los pesos NVFP4, y todo el proceso se ejecutó en una única GPU de 16 GB.

El paquete incluye además, sin modificar, el borrador de decodificación especulativa DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2), lo que permite acelerar la inferencia mediante decodificación especulativa dentro del motor Basalt.

## Capacidades

- Generación de texto en turco con morfología mejorada: sufijación correcta, formación de palabras y ausencia de mezcla con inglés o chino en el texto generado.
- Generación de texto en inglés (heredada del modelo base).
- Razonamiento con modo de pensamiento activado por defecto en las configuraciones recomendadas (la model card menciona etiquetas think).
- Capacidad de mezcla de expertos (MoE) con 3B parámetros activos, lo que reduce el coste computacional por token.
- Decodificación especulativa mediante el borrador DFlash2 incluido en el paquete.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas específicas.

## Casos de uso

- Generación de contenido editorial en turco: artículos, resúmenes y textos de marketing donde la morfología aglutinante del turco provoca errores en modelos multilingües genéricos; este ajuste corrige sufijos y evita fugas de inglés o chino.
- Atención al cliente en turco: conversaciones multi-turno con un modelo de razonamiento activado por defecto y salida lingüísticamente coherente, siempre que el contexto disponible en el hardware lo permita.
- Localización de productos y documentación: traducción y redacción de fichas, correos y materiales en turco con menor contaminación de inglés que el modelo base.
- Asistentes conversacionales con despliegue local en GPUs Blackwell de 16 GB (RTX 50 series, RTX PRO Blackwell, DGX Spark), donde el formato NVFP4 único y el borrador incluido simplifican el despliegue.
- Evaluación de pipelines de cuantización NVFP4: el modelo sirve como caso de estudio de ajuste LoRA fusionado sobre pesos de 4 bits sin alterar el tamaño del paquete.
- Generación de texto en inglés en entornos con restricciones de VRAM: al conservar el comportamiento general del base, puede usarse como modelo único bilingüe tr/en en hardware limitado.
- Investigación lingüística sobre morfología turca: comparar las salidas del modelo original y del ajustado con la misma semilla y el mismo muestreo (temperature 1.0, top_p 0.95, top_k 20), como muestran los ejemplos incluidos en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye comparaciones cualitativas mediante capturas de ejemplo entre el modelo original y el ajustado (temas de un atardecer de otoño lluvioso y de fotosíntesis), sin métricas numéricas.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (RTX 50 series, RTX PRO Blackwell o DGX Spark); el formato NVFP4 no funciona en arquitecturas anteriores.
- CUDA 13 o superior.
- VRAM: el paquete pesa 46,2 GB en disco, pero el autor documenta ejecución en una GPU de 16 GB mediante el perfil `--tier 16gb` del lanzador de Basalt (el tamaño del archivo no equivale a la VRAM necesaria, dado que el motor gestiona la carga por capas).
- Motor de inferencia: exclusivamente Basalt (repositorio MIT), siguiendo las instrucciones de Maxrio9/Qwen4-Basalt-NVFP4. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda el borrador DFlash2 incluido y el muestreo por defecto del modelo (temperature 1.0, top_p 0.95, top_k 20) con el modo de pensamiento activado.
- Recomendación de despliegue: descargar el archivo único con `hf download`, verificar el hash SHA-256 (5c185431665997bcb506f05e883572a8af37780d75925db29bb9bf7df2aa7c69) y arrancar con `tools/start.sh --tier 16gb --model ./models/Qwen4-35B-A3B-Turkce-NVFP4.basalt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Patatesdhdjxjdj/Qwen4-35B-A3B-Turkce | 35B totales / 3B activos | No disponible | Apache-2.0 | Basalt NVFP4 | Ajuste en turco; solo Blackwell; 0 descargas |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | Apache-2.0 | Basalt NVFP4 | Paquete original sobre el que se entrenó; reemplazo directo |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | Apache-2.0 | NVFP4 | Pesos cuantizados sin ajuste en turco |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache-2.0 | No disponible | Modelo base multilingüe; presenta los errores en turco que este ajuste corrige |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre el modelo base, hereda los sesgos de este, que tampoco se detallan.
- Riesgo de alucinación: el método de entrenamiento solo refuerza la elección correcta en posiciones con errores lingüísticos y congela el resto de probabilidades, por lo que la corrección morfológica no garantiza mayor veracidad factual.
- Idiomas: solo tr y en; no hay soporte evaluado para otras lenguas, y el ajuste puede degradar ligeramente el inglés al priorizar patrones turcos.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los NOTICE de todos los componentes (jesdga, RadixArk, Basalt, DFlash2) antes de redistribuir.
- Restricción de hardware severa: requiere NVIDIA Blackwell y CUDA 13+; no es ejecutable en A100, H100, RTX 4090 ni GPUs AMD.
- Formato único: solo existe la variante Basalt NVFP4; no hay GGUF, safetensors ni versiones de mayor precisión para otros motores.
- Madurez: repositorio creado y actualizado el mismo día (29-12-2026), con 0 descargas y 0 valoraciones; no hay evidencia de uso en producción.
- Verificar la integridad del archivo con el hash SHA-256 indicado antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Patatesdhdjxjdj/Qwen4-35B-A3B-Turkce
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete de partida: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Pesos NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/Maxrio9/basalt
- Recetas de Basalt para Qwen4: https://github.com/Maxrio9/Qwen4-Basalt-NVFP4
- Repositorio adicional de Basalt citado en la model card: https://github.com/jesdga95/basalt
