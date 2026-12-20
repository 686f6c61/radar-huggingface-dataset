# rootxsu/voxcpm2-acoustic-q8-gguf

## Resumen

VoxCPM2 Acoustic Q8 es una redistribución cuantizada del componente acústico del modelo de texto a voz VoxCPM2 de OpenBMB, empaquetada en formato GGUF por el usuario rootxsu. No se trata de un modelo nuevo ni reentrenado: únicamente cambia la precisión de almacenamiento de un subconjunto de pesos para reducir el tamaño y acelerar la inferencia en dispositivos móviles.

El archivo contiene únicamente la mitad acústica del pipeline de síntesis de voz (ResidualLM, LocEnc, LocDiT y AudioVAE), con los pesos lineales de ResidualLM y LocEnc cuantizados a Q8_0 y el resto mantenido en F16/F32. Con 912 millones de parámetros en los metadatos del Hub y un repositorio de 1,3 GB, está pensado para ejecutarse junto al componente BaseLM cuantizado en el runtime llama.cpp-omni.

Su relevancia radica en que permite clonación de voz y síntesis de habla en local sobre hardware de gama media (el autor cita un Dimensity 7200), bajo licencia Apache-2.0 heredada del modelo original. Es un artefacto de despliegue, no una contribución algorítmica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS de VoxCPM2 (ResidualLM + LocEnc + LocDiT + AudioVAE); arquitectura interna detallada no disponible |
| Parámetros totales | 912.440.644 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 en pesos lineales de ResidualLM y LocEnc; F16/F32 en LocDiT, AudioVAE, normas y sesgos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El archivo corresponde a la parte acústica de VoxCPM2, un sistema de texto a voz con clonación de voz desarrollado por OpenBMB. Según la model card, el pipeline se compone de cuatro módulos: ResidualLM, LocEnc, LocDiT y AudioVAE. En esta redistribución, los pesos lineales de ResidualLM y LocEnc se convierten de F16 a Q8_0, mientras que LocDiT, AudioVAE, normas y sesgos permanecen en F16 o F32.

El autor indica que LocDiT se mantuvo deliberadamente en F16 porque, en un teléfono con Dimensity 7200, sus matmuls en Q8_0 resultaron más lentos que en F16. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna de cada módulo más allá de su nombre y del uso de operaciones lineales.

El modelo debe ejecutarse junto con `VoxCPM2-BaseLM-Q4_K_M.gguf` del repositorio tc-mb/MiniCPM-V-Apps-gguf dentro del runtime llama.cpp-omni para VoxCPM2.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Clonación de voz, según las etiquetas del repositorio.
- Ejecución en dispositivo (on-device), orientada a teléfonos móviles.
- Integración con el runtime llama.cpp-omni mediante el emparejamiento con BaseLM Q4_K_M.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistentes de voz en aplicaciones móviles: el modelo está dimensionado (1,2 GB en Q8) para ejecutarse en teléfonos de gama media como el Dimensity 7200 citado por el autor, permitiendo síntesis local sin depender de la nube.
- Clonación de voz personalizada en apps de accesibilidad: usuarios que han perdido el habla podrían generar una voz sintética a partir de muestras, ejecutando el pipeline completo en el dispositivo con BaseLM Q4_K_M y este componente acústico.
- Lectura de texto en off-line: aplicaciones de lectura de artículos o libros que necesitan TTS sin conexión, aprovechando el formato GGUF y el runtime llama.cpp-omni.
- Integración en asistentes domésticos locales: dispositivos con recursos limitados que requieren respuestas habladas y no pueden alojar el modelo original de 1,8 GB en F16.
- Prototipado de pipelines TTS en investigación: investigadores que quieren evaluar VoxCPM2 en hardware consumer sin descargar los pesos completos en F16.
- Generación de avisos o locuciones en sistemas embebidos: el tamaño reducido y la licencia Apache-2.0 facilitan su inclusión en productos comerciales con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 1,2 GB en disco; se requiere además el BaseLM Q4_K_M del repositorio tc-mb/MiniCPM-V-Apps-gguf, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: no disponible. El autor cita ejecución en un teléfono con Dimensity 7200.
- Cabe en GPU consumer: no hay datos específicos, pero el tamaño del archivo (1,2 GB) sugiere que podría caber en GPUs con 4 GB o más de VRAM, siempre que se añada el BaseLM.
- Opciones de despliegue: runtime llama.cpp-omni para VoxCPM2.
- Latencia y throughput: no disponible. El autor señala que LocDiT en Q8_0 fue más lento que en F16 en Dimensity 7200, motivo por el que se mantuvo en F16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoxCPM2 Acoustic Q8 (este) | 912 M | No disponible | Apache-2.0 | GGUF | Componente acústico cuantizado, requiere BaseLM aparte |
| VoxCPM2 Acoustic F16 (original) | No disponible | No disponible | Apache-2.0 | GGUF | 1,8 GB, pesos en F16 |
| VoxCPM2 (openbmb) | No disponible | No disponible | Apache-2.0 | No disponible | Modelo base completo |

No se dispone de datos de rendimiento ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo completo: requiere el BaseLM Q4_K_M del repositorio tc-mb/MiniCPM-V-Apps-gguf para funcionar.
- La cuantización Q8_0 en ResidualLM y LocEnc puede introducir degradación de calidad respecto al F16 original; no se documenta una evaluación objetiva.
- En el dispositivo probado (Dimensity 7200), LocDiT en Q8_0 fue más lento que en F16, por lo que el rendimiento puede variar según el hardware.
- No se especifican idiomas soportados ni longitud de contexto.
- Riesgo de alucinación y sesgos: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero los pesos originales son de OpenBMB y esta es una redistribución; conviene verificar los términos del modelo base.
- El repositorio tiene 0 descargas y 1 like, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rootxsu/voxcpm2-acoustic-q8-gguf
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio del BaseLM y runtime: https://huggingface.co/tc-mb/MiniCPM-V-Apps-gguf
