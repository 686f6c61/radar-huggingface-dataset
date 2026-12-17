# XformAI-india/openai-gpt-xrt

## Resumen

`XformAI-india/openai-gpt-xrt` es una conversión del modelo `openai-community/openai-gpt` (el GPT original de 2018, 12 capas y 117 millones de parámetros) a formato `.xrt`, el formato de paquete único del runtime de inferencia on-device de XformAI. No se ha reentrenado nada: los pesos son los publicados originalmente y solo cambia el número de bits almacenados por peso entre las distintas variantes del repositorio.

El objetivo del proyecto es ejecutar un modelo de lenguaje en dispositivos móviles y portátiles sin depender de infraestructura en la nube. El repositorio ofrece seis paquetes cuantizados (16, 8, 6, 5, 4 y 3 bits por peso) que van de 238 MB a 68 MB, cada uno con el modelo completo, su tokenizador y su plantilla de chat embebidos en un único archivo.

La relevancia es limitada pero clara: se trata de una pieza de infraestructura de despliegue más que de un modelo nuevo. Es útil para quien necesite probar el runtime XRT con un modelo pequeño y bien conocido, o para experimentar con inferencia local en telefonía de gama media. El modelo base es un modelo de continuación de texto, no un modelo de chat, y su calidad está muy por debajo de los LLM actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-1 original) |
| Parametros totales | 117 millones (modelo base `openai-community/openai-gpt`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato `.xrt`) |
| Idiomas soportados | no disponibles (el tokenizador del modelo base es en inglés, en minúsculas) |
| Licencia | MIT |
| Formato de pesos | `.xrt` (paquete único con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo subyacente es el GPT-1 publicado por OpenAI en 2018 mediante `openai-community/openai-gpt`: un transformer decoder-only de 12 capas, 768 dimensiones de modelo y 12 cabezas de atención, con 117 millones de parámetros. Se entrenó originalmente sobre BookCorpus (unos 700 millones de tokens de libros en inglés) y se ajustó después para tareas específicas. El tokenizador es de tipo BPE en minúsculas con marcas de fin de palabra, lo que explica que el modelo genere prosa en minúsculas.

La contribución de `XformAI-india` no es de entrenamiento sino de conversión: los pesos se trasladan directamente desde el checkpoint publicado al formato `.xrt`, sin reentrenamiento ni ajuste fino. La única diferencia entre los seis archivos es el número de bits por peso; la variante de 3 bits usa calibración para el redondeo. El autor reporta que el paquete de 16 bits elige el mismo token que `transformers` en 96 de 96 posiciones y que el tokenizador coincide en 41.326 de 41.326 textos de prueba. No se documenta ningún proceso de RLHF, DPO ni instrucción.

## Capacidades

- Generación de texto por continuación: el modelo recibe el inicio de un texto y lo continúa; no es un modelo de chat ni sigue instrucciones.
- Producción de prosa narrativa en minúsculas; el autor indica que escribe "story prose" en todos los anchos de bits.
- No tiene token de fin de secuencia, por lo que genera hasta el límite de tokens solicitado.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.
- Capacidad multilingüe: no disponible; el tokenizador del modelo base está orientado al inglés.
- Ejecución en CPU de telefonía móvil y, opcionalmente, en GPU del dispositivo mediante `--gpu`, aunque el autor recomienda la ruta de CPU porque la ruta GPU redondea las entradas de cada matriz y produce continuaciones distintas.

## Casos de uso

- Pruebas de integración del runtime XRT: el paquete `.xrt` incluye pesos, tokenizador y plantilla en un solo archivo, lo que simplifica validar el pipeline de carga y ejecución en un dispositivo nuevo sin gestionar artefactos separados.
- Inferencia local en telefonía de gama media: con 68-79 MB en cuantización de 3-4 bits y 115 tokens/s en un MediaTek Dimensity 1200, es viable para demostraciones de autocompletado de texto sin conexión.
- Generación de texto de relleno en aplicaciones de prueba: útil para poblar interfaces o pruebas de carga con prosa en inglés generada localmente, sin coste de API.
- Educación y experimentación: permite a estudiantes ejecutar un transformer real en un móvil y comparar el efecto de la cuantización (16 frente a 3 bits) sobre la salida, con métricas de coincidencia de tokens reportadas por el autor.
- Benchmarking de cuantización: las seis variantes con tamaños y velocidades conocidas permiten medir el compromiso entre tamaño, velocidad y fidelidad de salida en un mismo hardware.
- Prototipado de aplicaciones offline en portátiles: el paquete de 16 bits (238 MB) cabe en cualquier equipo y sirve como referencia de fidelidad frente a `transformers` antes de pasar a variantes más comprimidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento son las velocidades de generación medidas por el autor en un MediaTek Dimensity 1200 con cuatro hilos en CPU:

| Archivo | Bits por peso | Tamano | Velocidad |
|---|---|---|---|
| `openai-gpt-q16.xrt` | 16 | 238 MB | 60 tokens/s |
| `openai-gpt-q8.xrt` | 8 | 123 MB | 96 tokens/s |
| `openai-gpt-q6.xrt` | 6 | 108 MB | 97 tokens/s |
| `openai-gpt-q5.xrt` | 5 | 93 MB | 97 tokens/s |
| `openai-gpt-q4.xrt` | 4 | 79 MB | 115 tokens/s |
| `openai-gpt-q3.xrt` | 3 | 68 MB | 115 tokens/s |

El autor reporta además una coincidencia de 96/96 tokens con `transformers` para el paquete de 16 bits y de 41.326/41.326 textos en el tokenizador.

## Requisitos de hardware

- VRAM estimada: no aplica en la ruta principal; el runtime está pensado para CPU de dispositivo. En GPU del dispositivo, el paquete más grande ocupa 238 MB de memoria.
- GPU recomendadas: no se especifican; el autor menciona ejecución en GPU de teléfono o portátil con `--gpu`, pero recomienda CPU por diferencias de redondeo.
- Cabe en cualquier GPU de consumo y en cualquier móvil actual: el paquete mínimo son 68 MB.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60-115 tokens/s en un MediaTek Dimensity 1200 con cuatro hilos en CPU, según la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `openai-gpt-xrt` | 117 M | no disponible | `.xrt` | MIT | Conversion on-device del GPT-1 |
| `openai-community/openai-gpt` | 117 M | no disponible | safetensors/PyTorch | MIT | Modelo base original, requiere `transformers` |
| GPT-2 small | 124 M | 1024 tokens | safetensors/GGUF | MIT | Alternativa contemporánea con mejor calidad y soporte amplio en llama.cpp |
| Modelos de 100-150 M en GGUF (p. ej. variantes pequeñas de Llama o Qwen) | ~100-150 M | variable | GGUF | variable | Ejecutables en móvil con llama.cpp; calidad muy superior |

La ventaja diferencial de este repositorio no es el modelo sino el empaquetado en `.xrt` para el runtime XRT; frente a GPT-2 small o modelos pequeños actuales, el GPT-1 original rinde peor en calidad de texto y no soporta instrucciones.

## Limitaciones y advertencias

- Es un modelo de continuación de texto, no de chat: no sigue instrucciones ni mantiene diálogo estructurado.
- No tiene token de fin de secuencia, por lo que la generación solo se detiene al alcanzar el límite de tokens solicitado.
- El tokenizador del modelo base es en inglés y en minúsculas; no hay soporte multilingüe documentado.
- Riesgo alto de alucinación y de texto incoherente: se trata de un modelo de 117 millones de parámetros entrenado en 2018 sobre BookCorpus.
- La ruta de ejecución en GPU (`--gpu`) produce continuaciones distintas de la ruta CPU por redondeo de las entradas de cada matriz; el autor recomienda usar CPU.
- La cuantización a 3 bits usa calibración; no se documenta la pérdida de calidad respecto a 16 bits más allá de la coincidencia de tokens del paquete de 16 bits.
- Licencia MIT, sin restricciones conocidas para uso comercial, igual que el modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El pipeline no está declarado en Hugging Face y la longitud de contexto no se especifica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/openai-gpt-xrt
- Modelo base: https://huggingface.co/openai-community/openai-gpt
