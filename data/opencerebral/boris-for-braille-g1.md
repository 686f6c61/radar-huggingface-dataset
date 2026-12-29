# opencerebral/Boris-For-Braille-G1

## Resumen

Boris-For-Braille-G1 es un modelo de lenguaje causal de 143,7 millones de parámetros publicado por OpenCerebral, derivado de Boris-2 mediante una conversión sin pérdida a Braille Unificado Inglés (UEB) de Grado 1 (no contraído). No se ha entrenado ni modificado ningún peso: el modelo conserva exactamente los pesos de Boris-2 y desplaza toda la adaptación al tokenizador, que normaliza la entrada en Braille Unicode de 6 puntos (U+2800–U+283F) a ASCII antes del BPE y decodifica la salida de vuelta a Braille Unicode oficial.

El objetivo es que un modelo pequeño pueda leer y escribir Braille nativo con una distribución de tokens prácticamente idéntica a la del modelo original en inglés. Según la model card, la paridad de tokens con `liblouis` en las tareas ARC y PIQA de Grado 1 oscila entre el 99,87 % y el 100 %. Es relevante porque permite integrar inferencia de texto en Braille en herramientas de accesibilidad, impresoras Braille y pipelines de conversión sin necesidad de un modelo de mayor tamaño.

Es un modelo base: continúa texto, pero no sigue instrucciones ni mantiene conversaciones de chat. La arquitectura es un transformer causal de 31 capas con ancho 512, 8 cabezas de 64, SwiGLU con dimensión interna 1664, una convolución causal de 3 taps sobre QKV y una tabla exacta de bigramas y trigramas insertada antes del bloque 2. La longitud de contexto es de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (probablemente tipo GPT) con conv causal de 3 taps en QKV y tabla exacta de n-gramas (bigramas/trigramas) antes del bloque 2 |
| Parametros totales | 143,7 M (111,9 M en bloques, 16,8 M en embeddings atados, 15,0 M en tabla de n-gramas); el Hub reporta 144.192.782 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (la model card solo cita evaluación en bfloat16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) y Braille Unificado Ingles (UEB) Grado 1 Unicode |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura y los pesos de Boris-2, un modelo causal de 143,7 M de parámetros con 31 capas de ancho 512, 8 cabezas de atención de 64 dimensiones y capas feed-forward SwiGLU con dimensión interna 1664. Incluye dos componentes destacables: una convolución causal de 3 taps aplicada a las proyecciones QKV, y una tabla exacta de bigramas y trigramas que se aplica antes del bloque 2. El vocabulario tiene 32.768 entradas y mantiene los embeddings atados.

No se ha realizado ningún paso de entrenamiento adicional: la model card indica explícitamente "exact weights, 0 steps trained". Los cambios se concentran en `tokenizer.json`, generado reproduciblemente con `build_tokenizer.py` en Rust `tokenizers`. El normalizador deja pasar el ASCII inglés sin cambios y convierte Braille UEB Grado 1 Unicode (espacios U+2800, indicadores numéricos ⠼, terminadores de Grado 1 ⠰, mayúsculas simples, de palabra y de pasaje con ⠠ / ⠠⠠ / ⠠⠠⠠…⠠⠄, y puntuación UEB) a ASCII antes del BPE ByteLevel. El decodificador ejecuta el ByteLevel original, fusiona piezas entre fronteras de tokens y emite Braille Unicode UEB Grado 1 oficial. La model card no ofrece datos sobre el corpus de entrenamiento de Boris-2, su composición, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto causal en Braille UEB Grado 1 Unicode y en ASCII inglés.
- Lectura nativa de Braille de 6 puntos (U+2800–U+283F), incluidos espacios braille, indicadores numéricos, signos de mayúscula y puntuación UEB.
- Escritura de Braille UEB Grado 1 como salida directa del decodificador, sin conversión posterior externa.
- Exportación a BRF (Braille ASCII norteamericano con `\r\n` y saltos de página `\x0c`, con cabecera opcional Index Braille `ESC D`) y a XML PEF mediante `emboss.py`.
- Paridad de distribución de tokens con Boris-2 por conservar los pesos sin modificar.
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para `en`.
- Tool calling, function calling, agentes y razonamiento multiturno: no disponible; es un modelo base y no sigue instrucciones.
- Modo de pensamiento o etiquetas think: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Conversión de texto inglés a Braille para impresoras y líneas Braille: el decodificador emite directamente Unicode UEB Grado 1 y `emboss.py` lo exporta a BRF o PEF listo para embosser, lo que elimina una capa de traducción externa.
- Normalización de documentos Braille a ASCII para su procesado: el normalizador convierte Braille UEB G1 a ASCII antes del BPE, de modo que el modelo puede consumir entradas Braille y producir continuaciones coherentes en el mismo formato.
- Completado y extrapolación de corpus Braille: como modelo causal, es adecuado para completar listas, transcripciones y textos en Braille en herramientas de accesibilidad que necesitan sugerencias de continuación.
- Evaluación y benchmark de sistemas de accesibilidad: proporciona una línea base pequeña con licencia Apache 2.0 para comparar pipelines de conversión Braille frente a conjuntos como BrailleBench, ARC-E-Braille o PIQA-Braille.
- Generación de material didáctico de Grado 1: el modelo puede producir ejercicios y textos no contraídos en Braille Unicode, útiles para entrenamiento de lectores principiantes que aún no usan contracciones.
- Integración en pipelines de accesibilidad en el navegador o en dispositivos: con 143,7 M de parámetros y cuantización adecuada, puede ejecutarse en GPU de consumo o en CPU para renderizar Braille en tiempo real en herramientas de lectura.
- Comprobación de cobertura de contracciones en herramientas de transcripción: el benchmark ContractionBench de BrailleBench (36,89 frente a 24,59 de Boris-2 en inglés) sirve para validar la lógica de segmentación de contracciones de un conversor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (zero-shot, pesos bfloat16, `acc_norm` normalizado por longitud de carácter/celda):

| Benchmark | Elementos | Boris-2 (ingles) | Boris-2 (UTF-8 G1 crudo, n=500) | Boris for Braille (G1) |
|---|---:|---:|---:|---:|
| ARC-E-Braille | 2.376 | 59,68 | 29,80 | **59,89** |
| ARC-C-Braille | 1.172 | 31,74 | 23,20 | **32,08** |
| PIQA-Braille | 1.838 | 72,96 | 53,60 | **73,07** |
| BrailleSwag | 10.042 | **50,24** | 35,20 | 49,95 |
| Media de 4 tareas | 15.428 | 53,66 | 35,45 | **53,75** |

| BrailleBench (capacidades nativas en Braille) | Elementos | Boris-2 (EN) | Boris for Braille (G1) |
|---|---:|---:|---:|
| DotSense | 262 | 30,92 | **42,75** |
| ContractionBench (longitud emparejada) | 122 | 24,59 | **36,89** |
| BrailleQA | 40 | 27,50 | 27,50 |

En los splits de Grado 2 contraído (`g2`, n=500), el G1 obtiene una media de 34,40, cerca del 34,25 de Boris-2 crudo; por eso existe Boris for Braille (G2). La paridad de tokens con `liblouis` en ARC y PIQA Grado 1 se sitúa entre el 99,87 % y el 100,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 143,7 M de parámetros, en bfloat16 los pesos ocupan aproximadamente 0,29 GB; en fp32, unos 0,58 GB (el repositorio pesa 0,6 GB).
- GPU recomendadas: no especificadas por el autor. Como referencia de tamaño, el modelo cabe con holgura en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y de gama profesional como A100 o H100, donde el cuello de botella sería la latencia, no la memoria.
- Cabe en GPU de consumo: sí, con cualquier GPU con al menos 1–2 GB de VRAM libre una vez cargado el modelo y el vocabulario de 32.768 tokens.
- Opciones de despliegue: transformers (librería declarada, con `AutoModelForCausalLM` y `AutoTokenizer`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la presencia de código personalizado (`custom_code`) y de un normalizador/decodificador en Rust dentro de `tokenizer.json` obliga a usar el tokenizador exacto del repositorio para preservar la salida Braille.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No hay datos de otros modelos de Braille en la información proporcionada para comparar directamente. La comparación natural es con el propio modelo base:

| Modelo | Parametros | Contexto | Media 4 tareas Braille | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Boris-For-Braille-G1 | 143,7 M | 2048 | 53,75 | Apache 2.0 | Hugging Face (`opencerebral/Boris-For-Braille-G1`) |
| Boris-2 (ingles) | 143,7 M | 2048 | 53,66 | Apache 2.0 | Hugging Face (`opencerebral/Boris-2`) |
| Boris-For-Braille-G2 | No disponible | No disponible | No disponible (G1 en g2: 34,40) | Apache 2.0 | Hugging Face (`opencerebral/Boris-For-Braille-G2`) |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene chat y no debe usarse en pipelines de agentes esperando formato de respuesta estructurado.
- Solo está etiquetado para inglés y Braille UEB Grado 1; no se documenta soporte de otros idiomas ni de Braille Grado 2 contraído.
- El contexto máximo es de 2048 tokens, insuficiente para documentos largos sin troceado.
- Los resultados de Grado 2 son malos (34,40 de media en `g2`), por lo que no debe usarse para Braille contraído propio de libros impresos y embossers; para ello existe la variante G2.
- Riesgo de alucinación: como todo modelo causal de 143,7 M parámetros, puede generar continuaciones plausibles pero incorrectas en tareas factuales; ARC-C-Braille (32,08) confirma este límite.
- La conversión depende del tokenizador exacto del repositorio; sustituirlo por uno estándar rompe la paridad de tokens y la salida Braille.
- La model card no detalla los sesgos, los datos de entrenamiento de Boris-2 ni mediciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, aunque la ausencia de documentación sobre el corpus de entrenamiento de Boris-2 impide evaluar riesgos derivados de datos sesgados.
- La arquitectura requiere `trust_remote_code` o soporte de código personalizado en transformers; no es un despliegue estándar sin dependencias adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencerebral/Boris-For-Braille-G1
- Organización OpenCerebral: https://huggingface.co/opencerebral
- Modelo base Boris-2: https://huggingface.co/opencerebral/Boris-2
- Variante de Grado 2: https://huggingface.co/opencerebral/Boris-For-Braille-G2
- Dataset BrailleBench: https://huggingface.co/datasets/opencerebral/BrailleBench
- Dataset ARC-E-Braille: https://huggingface.co/datasets/opencerebral/ARC-E-Braille
- Dataset ARC-C-Braille: https://huggingface.co/datasets/opencerebral/ARC-C-Braille
- Dataset PIQA-Braille: https://huggingface.co/datasets/opencerebral/PIQA-Braille
- Dataset BrailleSwag: https://huggingface.co/datasets/opencerebral/BrailleSwag
- Licencia Apache 2.0 en el repositorio: https://huggingface.co/opencerebral/Boris-For-Braille-G1/blob/main/LICENSE
- Wiki de OpenCerebral: https://wiki.kunix.org/
- Sitio de OpenCerebral: https://oc.kunix.org/
