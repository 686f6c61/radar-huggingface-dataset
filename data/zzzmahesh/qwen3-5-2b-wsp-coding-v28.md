# zzzmahesh/Qwen3.5-2B-WSP-Coding-v28

## Resumen

Qwen3.5-2B-WSP-Coding-v28 es un checkpoint experimental derivado de Qwen/Qwen3.5-2B (revisión 15852e8c) mediante una técnica de edición de pesos en espacio de pesos (weight-space programming, WSP) aplicada por el usuario zzzmahesh. El modelo conserva la arquitectura y el tamaño del original —2.274.069.824 parámetros en BF16, checkpoint completo de 4,6 GB en safetensors— y solo modifica un tensor: `model.layers.23.mlp.down_proj.weight`, con un cambio relativo del 0,496 % en la matriz.

El objetivo declarado no es mejorar la capacidad general de programación, sino aumentar la tasa de acierto en un flujo controlado de dos ficheros (Python y Java) con selección de fichero y reparación de parches visibles. En ese escenario concreto, el autor reporta 6/16 proyectos resueltos frente a 2/16 del modelo base, con 80 % de reproducibilidad individual de los veredictos cambiados y un p-valor emparejado no ajustado de 0,375.

Es relevante como pieza de investigación sobre edición de modelos y control de deriva, no como modelo de producción. El propio autor advierte de regresiones: con acceso a fichero suministrado el modelo editado resuelve menos proyectos (11/16 frente a 13/16) y pierde ambos pipelines de cuerpo de función previamente resueltos por el base (0/4 frente a 2/4).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (arquitectura `qwen3_5`, pesos bajo `model.language_model`) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el estudio uso BF16; el repo contiene checkpoint completo en BF16) |
| Idiomas soportados | No disponibles (solo se evaluo la via de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo y tensor de reemplazo en `wsp/replacement.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B en su revisión 15852e8c16360a2fea060d615a32b45270f8a8fc, entrenado y evaluado con Transformers 5.22.2, PyTorch 2.15.0 en CPU y precisión BF16. La modificación no es un fine-tuning convencional: el autor aplica una corrección supervisada sin gradientes sobre una única proyección residual final (`model.language_model.layers.23.mlp.down_proj.weight`).

El ajuste emplea 18 operaciones en Python y Java; ocho operaciones independientes por lenguaje seleccionan entre correcciones de margen vectoriales y escalares con huecos de 1 y 4. La configuración elegida, `coupled1`, eleva los tokens correctos en modo teacher-forced de 94 a 121 sobre 136. El cambio relativo de la matriz es del 0,496 %. El autor verifica la identidad del tensor base y del tensor editado mediante huellas SHA-256 (por ejemplo, `1706e508...` para el peso base y `35bab989...` para el editado). No hay datos sobre datos de preentrenamiento, tokens de entrenamiento ni uso de RLHF/DPO en el modelo base ni en esta edición.

## Capacidades

- Generación de texto conversacional y completado de código en Python y Java, evaluado únicamente en la ruta de texto.
- Selección de fichero entre tres opciones, generación de expresiones de retorno (20 tokens por expresión) y elección de parche entre tres opciones con reparación tras fallo visible.
- Razonamiento multi-paso acotado mediante un controlador externo con bucle de test y reintento.
- Tool calling nativo con una sola herramienta y think desactivado: 4/4 en el modelo editado y 4/4 en el base, medidas por nombre exacto, argumento y estado de stop.
- Escritura de cuerpos de función completos con un máximo de 96 tokens por intento y un reintento (capacidad presente pero con regresión frente al base).
- Capacidad multimodal definida en las etiquetas (image-text-to-text), aunque el autor declara que el rendimiento multimodal no se ha probado.

## Casos de uso

- Investigación en edición de pesos: comparar el efecto de una corrección de baja magnitud (0,496 % de cambio relativo) en una sola proyección frente al modelo base, con verificación por hash y trazabilidad en `wsp.json`.
- Estudio de deriva de comportamiento: usar el chequeo de control del autor (cambios en la siguiente tokenización de prefijos no relacionados) para medir si una edición introduce efectos colaterales no deseados.
- Evaluación reproducible de pipelines controlados: el flujo de dos ficheros con selección entre tres candidatos y reparación tras fallo visible permite medir de forma determinista aciertos por diseño (Python y Java), con 16 casos agrupados en 8 diseños.
- Benchmarking de reparación con parches: las pruebas sobre h11 0.16.0 y FastCSV 2.2.2, con éxito condicionado a igualar conteos de tests limpios (78 y 173) más dos comprobaciones de API y una repetición, sirven para validar experimentos de reparación sin menú de soluciones.
- Docencia y metodología de evaluación: ejemplo de diseño de estudio que separa métricas de ruta principal, sin reintentos, con fichero suministrado y de control, útil para enseñar por qué una mejora parcial no implica mejora general.
- Verificación de integridad de checkpoints: el script de reemplazo de un solo tensor con aserciones de huella SHA-256 y comprobación de forma y dtype es directamente reutilizable como plantilla de auditoría de pesos editados.

## Benchmarks y rendimiento

Resultados reportados por el autor en el flujo controlado de dos ficheros (Python /8, Java /8, total /16):

| Metrica | Stock | WSP v28 |
|---|---|---|
| Python (/8) | 2 | 3 |
| Java (/8) | 0 | 3 |
| Full (/16) | 2 | 6 |
| Sin reintentos (/16) | 0 | 1 |
| Fichero suministrado (/16) | 13 | 11 |
| Módulos iniciales (/32) | 14 | 15 |
| Cambios de control (/8) | 0 | 0 |

Datos complementarios:

| Prueba | Stock | WSP v28 |
|---|---|---|
| FastCSV 2.2.2 (reparación upstream) | Si | Si |
| h11 0.16.0 (reparación upstream) | No | No |
| Cuerpos de función, 4 pipelines | 2/4 | 0/4 |
| Tool calling nativo (think desactivado) | 4/4 | 4/4 |

Estadística del estudio: en la ruta principal la edición gana 5 proyectos y pierde 1; de 6 veredictos cambiados, 6 se reproducen individualmente. El p-valor emparejado de sign-flip no ajustado sobre 8 grupos de diseño es 0,375. Con tres órdenes de fichero distintos, el stock resuelve [2, 5, 6] y el editado [6, 8, 5]. El autor señala que las comparaciones son exploratorias y sensibles a la mezcla de tareas, la disposición de lotes y el orden de opciones. No se han publicado datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos completos en BF16: 2,27 mil millones de parámetros, aproximadamente 4,5 GB de VRAM para los pesos; el repositorio ocupa 4,6 GB.
- Inferencia con cuantización a 8 bits o 4 bits: la VRAM necesaria se reduce a unos 2,5 GB (8 bits) o 1,5 GB (4 bits) para los pesos, más el coste de la caché KV. Los tipos de cuantización concretos no están listados por el autor.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en BF16; en 4–6 GB si se cuantiza. No se especifica una lista de GPU recomendadas.
- Despliegue: la librería declarada es `transformers` (`AutoModelForCausalLM`), y la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. El autor no ha probado vLLM, llama.cpp, Ollama ni TGI; el estudio se ejecutó en CPU con BF16.
- Latencia y throughput: no disponibles. Los únicos límites operativos documentados son 20 tokens por expresión en el flujo de retorno y 96 tokens por intento en el flujo de cuerpos de función.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el estudio | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base, rev. 15852e8c) | 2.274.069.824 | No disponible | 2/16 en ruta principal; 13/16 con fichero suministrado | Apache 2.0 | Publicado |
| Qwen3.5-2B-WSP-Coding-v28 | 2.274.069.824 | No disponible | 6/16 en ruta principal; 11/16 con fichero suministrado | Apache 2.0 | Experimental, 0 descargas y 0 likes |
| Otras variantes WSP del mismo autor | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente al base, la edición sube la ruta principal (2/16 a 6/16) y el recuerdo de fichero correcto pero empeora el escenario con fichero suministrado, la ruta sin reintentos (0/16 a 1/16) y los pipelines de cuerpo de función (2/4 a 0/4). No se dispone de resultados comparativos con modelos de otros autores.

## Limitaciones y advertencias

- El propio autor declara que los resultados no demuestran una mejora general de programación ni de comportamiento de agente.
- Regresión documentada: con acceso a fichero suministrado el modelo editado resuelve menos proyectos (11/16 frente a 13/16) y pierde los dos pipelines de cuerpo de función que el base resolvía.
- Muestra pequeña: 8 diseños, 16 casos por ruta principal; el p-valor de sign-flip no ajustado (0,375) no alcanza significación estadística.
- Sensibilidad alta a la mezcla de tareas, la disposición de lotes y el orden de las opciones; con tres órdenes de fichero los resultados varían entre [2, 5, 6] y [6, 8, 5].
- Solo se evaluó la ruta de texto; el rendimiento multimodal (etiqueta image-text-to-text) está sin probar.
- No hay datos de sesgos conocidos, idiomas soportados ni longitud de contexto verificada; el efecto de la edición en otras lenguas y en usos fuera del dominio estudiado es desconocido.
- Licencia Apache 2.0, sin restricciones comerciales declaradas, pero los creadores originales de Qwen no respaldan esta modificación independiente.
- No apto como sustituto de producción: la edición está instalada experimentalmente y verificada por huellas, y el autor restaura el base tras las pruebas.
- Riesgo de alucinación y deriva: el chequeo de control da 0 cambios de 8, pero solo sobre el conjunto de prefijos probado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-2B-WSP-Coding-v28
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Metadatos y comparaciones agrupadas: https://huggingface.co/zzzmahesh/Qwen3.5-2B-WSP-Coding-v28/blob/main/wsp.json
- Casos y trazas por brazo: https://huggingface.co/zzzmahesh/Qwen3.5-2B-WSP-Coding-v28/tree/main/wsp
- Tensor de reemplazo: https://huggingface.co/zzzmahesh/Qwen3.5-2B-WSP-Coding-v28/blob/main/wsp/replacement.safetensors
- Licencia: https://huggingface.co/zzzmahesh/Qwen3.5-2B-WSP-Coding-v28/blob/main/LICENSE
- Proyectos usados en las pruebas: h11 0.16.0 (https://github.com/python-hyper/h11) y FastCSV 2.2.2 (https://github.com/osiegmar/FastCSV)
