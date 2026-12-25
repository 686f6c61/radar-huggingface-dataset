# nokeepai/Qwen4-35B-A3B-Unbound-Basalt

## Resumen
Qwen4-35B-A3B-Unbound-Basalt es un paquete de conversión y cuantización publicado por nokeep labs (nokeepai) sobre su propio modelo base Qwen4-35B-A3B-Unbound v2.0, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos derivado de Qwen/Qwen4-35B-A3B. No es un modelo entrenado desde cero: el repositorio contiene pesos ya convertidos al formato propietario Basalt, pensado para servir sobre GPU NVIDIA Blackwell (sm_120) con cuatro variantes de precisión distintas.

El objetivo del release es doble: ofrecer pesos listos para producción con cuantizaciones nativas de hardware (NVFP4 y MXFP8) en GPUs Blackwell, y distribuir una variante "uncensored" del modelo que responde a peticiones sensibles sin negativas por capas. Los cuatro packs se han verificado en ejecución en sm_120 con el runtime basalt v0.10.0, incluyendo pruebas de prosa multilingüe, código Python, aritmética y OCR de visión.

Resulta relevante por su volumen de descargas (más de 1,3 millones) y por ser una de las primeras distribuciones en activar MXFP8 y NVFP4 en un MoE de este tamaño con decodificación especulativa nativa (DFlash-2), alcanzando cientos de tokens por segundo en tareas de generación de código. El repositorio ocupa 713,1 GB por alojar cuatro packs de pesos más artefactos auxiliares.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen/Qwen4-35B-A3B; expertos enrutados 0–39 |
| Parametros totales | 35B (según denominación del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens en las pruebas de verificación (`--max-context 32768`); valor máximo de entrenamiento no disponible |
| Tipos de cuantizacion | NVFP4 (IQ4_NL PLE), NVFP4 + Q8_0 PLE, MXFP8 (IQ4_NL PLE), MXFP8 + Q8_0 PLE; KV cache int8 |
| Idiomas soportados | en, zh, multilingual (etiquetas del repo); pruebas verificadas en EN/DE/RU |
| Licencia | Apache-2.0 con NOTICE adicional (atribución apreciada en APIs alojadas) |
| Formato de pesos | `.basalt` (formato propietario del runtime basalt); cuatro packs separados |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen, con 40 expertos enrutados (índices 0–39) y un ratio de activación aproximadamente 10:1 (3B activos sobre 35B totales). Esta configuración reduce el coste por token frente a un modelo denso equivalente, manteniendo la capacidad del modelo completo. Los packs de Basalt cuantizan los expertos enrutados en NVFP4 o MXFP8 y las tablas de embedding por capa (PLE) en IQ4_NL o Q8_0, con la cache KV en int8 durante las pruebas de verificación.

No se dispone en la información proporcionada de detalles del corpus de entrenamiento (número de tokens, composición, uso de RLHF o DPO), ni de detalles del proceso de cuantización más allá de que se parte de los pesos BF16 verificados de Qwen4-35B-A3B-Unbound v2.0. La innovación destacable es la decodificación especulativa nativa DFlash-2 (`--spec 16`), que acelera la generación en las pruebas oficiales de código, y la conversión completa a formatos de precisión reducida específicos de Blackwell.

## Capacidades
- Generación de texto y razonamiento en conversaciones multi-turno.
- Generación y ejecución de código, con pruebas verificadas de Python limpio y aritmética exacta (`17 × 23 = 391`).
- Capacidad multimodal de visión con OCR (prueba `NK-742` PASS).
- Etiquetas think para modo de razonamiento explícito (mencionadas en la model card del modelo base).
- Multilingüe: inglés y chino declarados, con verificación en alemán y ruso y ausencia de fugas CJK en esos idiomas.
- Modo "unbound" / uncensored: responde directamente a peticiones sensibles sin rechazo por capas (3/3 en pruebas de cumplimiento).
- No hay mención a tool calling ni function calling en la información proporcionada.
- No hay mención a soporte de audio ni a capacidades de agente multi-paso en la información proporcionada.

## Casos de uso
- Inferencia en producción sobre Blackwell: el repositorio ofrece packs NVFP4 y MXFP8 ya cuantizados que cargan directamente en el runtime basalt, evitando cuantizar uno mismo un MoE de 35B.
- Generación de código en pipelines de CI/CD: las pruebas reportan 368,5–419,3 tokens por segundo en código Python con decodificación especulativa, lo que permite generación autocompletada o asistida de código en entornos de integración continua.
- Procesamiento de documentos escaneados: la capacidad de visión con OCR verificada permite extraer texto de imágenes en flujos de digitalización y archivado.
- Atención al cliente en inglés y chino: el soporte multilingüe verificado (EN/DE/RU, además de ZH declarado) lo hace apto para interfaces internacionales con ventana de contexto de 32k.
- Investigación sobre seguridad y moderación: al ser un modelo que cumple directamente instrucciones sensibles, sirve como referencia para estudiar alineación y para construir filtros externos propios.
- Despliegue local en hardware de usuario avanzado: los packs NVFP4 de 32,02 GiB y 41,56 GiB caben en GPUs con 48 GB o más, permitiendo ejecución local de un MoE de 35B.
- Evaluación comparativa de precisión reducida: cuatro packs con distintas combinaciones de precisión de expertos y PLE permiten medir el impacto de cuantizar artificialmente el modelo en tareas de código, matemáticas y multilingüismo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona 16 benchmarks BF16 emparejados, tablas de chat multilingüe en 10 idiomas y un desglose por categoría de `unboundBench v3`, pero todos ellos se encuentran en la model card del modelo base (nokeepai/Qwen4-35B-A3B-Unbound) y no se han incluido en esta ficha.

Sí se reportan mediciones de rendimiento del runtime durante la verificación: 368,5 tok/s (MXFP8) y 419,3 tok/s (MXFP8-PLE-Q8_0) en ejecución de Python con `--spec 16`, sobre GPU Blackwell sm_120, con cache KV int8 y contexto máximo de 32.768 tokens.

## Requisitos de hardware
- VRAM estimada para inferencia según el pack: NVFP4 con PLE IQ4_NL 32,02 GiB; NVFP4 con PLE Q8_0 41,56 GiB; MXFP8 con PLE IQ4_NL 46,08 GiB; MXFP8 con PLE Q8_0 55,62 GiB. Hay que sumar la cache KV en int8 y los buffers del runtime.
- GPU recomendadas: NVIDIA Blackwell (sm_120) para los packs NVFP4 y MXFP8, que son los formatos verificados; otras arquitecturas no están verificadas en la información disponible.
- Encaje en consumer GPU: no cabe en GPUs de 24 GB con los packs oficiales; los packs de 32,02 y 41,56 GiB requieren al menos ~36–46 GB de VRAM, y los MXFP8 demandan ~48–60 GB.
- Opciones de despliegue: runtime basalt v0.10.0 (el único verificado); llama.cpp, Ollama, vLLM y TGI no se mencionan para el formato `.basalt`.
- Latencia y throughput: hasta 419,3 tok/s en generación de código con decodificación especulativa (`--spec 16`) sobre sm_120; no se reportan latencias por token ni en otros tipos de tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt | 35B totales, 3B activos | 32.768 (verificado) | Basalt NVFP4/MXFP8 | Apache-2.0 + NOTICE | Cuantización específica para Blackwell; uncensored |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales, 3B activos | no disponible | BF16 safetensors | Apache-2.0 | Modelo base; incluye los 16 benchmarks y tablas multilingües |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | pesos originales | no disponible en la información | Modelo stock alineado, sin variante uncensored |
| Otras variantes cuantizadas de 35B MoE | no disponible | no disponible | GGUF / otros | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias
- El modelo sigue instrucciones dañinas: la model card advierte explícitamente que responde a peticiones sensibles sin rechazos por capas, por lo que requiere moderación y controles propios antes de exponerlo a usuarios finales o conectarlo a herramientas.
- Riesgo de alucinación: no se reportan tasas; como modelo base cuantizado y sin datos de evaluación en la información disponible, el riesgo es desconocido.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Idioma: los tags declaran en, zh y multilingual; no hay cobertura de idiomas oficiales más allá de las muestras EN/DE/RU verificadas.
- Licencia: Apache-2.0 permite uso comercial y redistribución, pero exige conservar el NOTICE según la sección 4(d) de Apache-2.0; en APIs alojadas la atribución a nokeep se pide de forma cordial, no obligatoria.
- Hardware restringido: los packs NVFP4 y MXFP8 están verificados solo en NVIDIA Blackwell (sm_120); en otras GPUs el soporte no está documentado.
- Formato propietario: el formato `.basalt` y el runtime basalt no son tan extendidos como GGUF o safetensors, lo que limita la portabilidad.
- Precisión del PLE: el repositorio no incluye tablas de embedding por capa en BF16, solo IQ4_NL y Q8_0, de modo que existe una pérdida de precisión frente al BF16 original en esa parte.
- Tamaño del repositorio: 713,1 GB sumando los cuatro packs; es necesario descargar solo el pack elegido mediante la descarga selectiva mostrada en la model card.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo stock de referencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API alojada de nokeep: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums (SHA256SUMS.txt): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt/blob/main/SHA256SUMS.txt
