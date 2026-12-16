# richardyoung/Qwen3.8-27B-DiM-heretic-GGUF

## Resumen

`richardyoung/Qwen3.8-27B-DiM-heretic-GGUF` es una cuantizacion en formato GGUF de un modelo de lenguaje de ~26,9 mil millones de parametros derivado de la familia Qwen3.8 (27B). Lo publica el usuario `richardyoung` y esta orientado a inferencia local con llama.cpp y Ollama. El sufijo "heretic" y las etiquetas `abliterated` y `uncensored` indican que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los comportamientos de negativa del modelo base, un procedimiento habitual en la comunidad de investigacion sobre alineamiento.

El modelo se distribuye exclusivamente en ingles (`en`), con licencia Apache 2.0, y el repositorio pesa 86,5 GB, lo que refleja la presencia de multiples niveles de cuantizacion. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. Por su tamano y su naturaleza experimental, esta pensado para investigacion sobre robustez de alineamiento y para despliegues locales en hardware de gama alta, no para uso comercial en produccion sin una evaluacion previa.

La relevancia actual del modelo radica en que combina un tamano de 27B —el punto dulce para inferencia en una sola GPU de 48-80 GB con cuantizacion de 4-8 bits— con una modificacion deliberada del comportamiento de rechazo, lo que lo convierte en una referencia practica para estudiar como la ablacion afecta a la seguridad, la utilidad y la coherencia del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8; detalles de capas y atencion no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `richardyoung/Qwen3.8-27B-DiM-heretic` mas alla de su pertenencia a la familia Qwen3.8 y de su naturaleza de modelo de generacion de texto conversacional. El recuento de parametros (26.895.998.464) corresponde al modelo base sin cuantizar; los ficheros GGUF del repositorio son versiones cuantizadas de esos pesos.

El elemento diferencial es el proceso de "abliteracion" (heretic) aplicado sobre el modelo base: se identifican y eliminan o proyectan las direcciones del espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deja de emitir negativas sistematicas. La etiqueta `imatrix` indica que las cuantizaciones se han calibrado con una matriz de importancia para preservar mejor las capas sensibles. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. El repositorio incluye una referencia a `arxiv:2611.17846`, presumiblemente el articulo asociado a la tecnica, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones generales, heredados del modelo base Qwen3.8.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen3.8, aunque no verificadas en esta ficha).
- Comportamiento reducido de rechazo: el modelo tiende a responder a peticiones que el modelo base rechazaria, lo que es el proposito declarado de la modificacion "heretic".
- Ejecucion local mediante llama.cpp y Ollama, con soporte de cuantizacion GGUF e imatrix.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para medir experimentalmente como la ablacion de direcciones de rechazo afecta a la tasa de respuestas daninas, la coherencia y la utilidad general, comparando contra el modelo base sin modificar.
- Evaluacion de tecnicas de cuantizacion: al publicarse con imatrix y en multiples niveles GGUF, permite estudiar la degradacion de calidad por bit y calibrar recetas de cuantizacion para modelos de ~27B.
- Inferencia local en estacion de trabajo: con 27B de parametros y cuantizacion de 4 bits, el modelo cabe en una GPU consumer de 24 GB (por ejemplo, RTX 4090) o en una GPU profesional de 48-80 GB, lo que facilita experimentos sin depender de la nube.
- Generacion de texto en ingles sin filtros para prototipos creativos: escritura de ficcion, guiones o dialogos donde el rechazo del modelo base resulta molesto, siempre que el contenido cumpla la legislacion aplicable.
- Banco de pruebas de red teaming: usar el modelo como generador de intentos de jailbreak o de contenido adversario en un entorno controlado para entrenar clasificadores de seguridad.
- Integracion en pipelines de Ollama: al estar disponible en formato GGUF, puede servirse con `ollama run` para pruebas rapidas de prompts y comparativas de latencia en local.
- Estudio de comportamiento multilingue: aunque solo declara ingles, permite analizar hasta que punto el modelo mantiene coherencia cuando se le consulta en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con cuantizacion de 4 bits (Q4_K_M), 24-28 GB con 6 bits y 32-36 GB con 8 bits, para un modelo de ~26,9B de parametros.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para precision completa o 8 bits; RTX 4090 (24 GB) o RTX 5090 para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, en RTX 4090/5090 con cuantizacion de 4 bits; en tarjetas de 16 GB solo con cuantizaciones agresivas (Q3 o inferiores) y posible descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen3.8-27B-DiM-heretic-GGUF | ~26,9B | No disponible | Apache 2.0 | GGUF | Version abliterada, solo ingles, acceso restringido |
| richardyoung/Qwen3.8-27B-DiM-heretic | ~26,9B | No disponible | Apache 2.0 | Safetensors (base) | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen3.8-27B (modelo original de la familia) | ~27B | No disponible | Apache 2.0 | Safetensors / GGUF | Modelo de referencia sin modificacion de rechazo |
| Otros GGUF abliterados de ~27B (comunidad) | ~27B | Variable | Variable | GGUF | Alternativas similares en proposito, no verificadas en esta busqueda |

La comparativa se limita a los datos disponibles; no se dispone de cifras de rendimiento para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- La ablacion de rechazo elimina salvaguardas: el modelo puede generar contenido danino, ilegal o inseguro que el modelo base rechazaria. No debe exponerse a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al tratarse de una modificacion de pesos, la coherencia puede degradarse respecto al modelo original.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador; conviene revisar las condiciones de acceso restringido del repositorio.
- Repositorio con muy baja adopcion (1 descarga, 0 likes en el momento de la consulta) y acceso gated: no hay evidencia comunitaria de estabilidad ni de calidad de las cuantizaciones.
- El articulo referenciado (`arxiv:2611.17846`) no ha podido verificarse en la informacion proporcionada; la metodologia exacta de ablacion es desconocida.
- No se documentan capacidades de tool calling, agentes o vision, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic
- Articulo referenciado: https://arxiv.org/abs/2611.17846 (no verificado)
