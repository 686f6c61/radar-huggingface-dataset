# riyan-ghouri/rg-1-gguf

## Resumen

`rg-1-gguf` es una cuantizacion GGUF en formato Q4_K_M del modelo `Qwen/Qwen3-4B-Instruct-2507`, afinado mediante QLoRA por Riyan Ghouri y publicado por el usuario `riyan-ghouri`. Su proposito es servir como modelo offline embebido en la aplicacion Android `rg-agent`, que lo instala con un toque y lo ejecuta en el dispositivo mediante `llama.cpp` cuando no hay conectividad.

El repositorio contiene un unico archivo de pesos, `rg-1-q4_k_m.gguf`, de 2.497.280.960 bytes (unos 2,5 GB), derivado de un modelo base de 4.022.468.096 parametros. El contexto, la licencia y los idiomas no estan declarados en los metadatos del Hub ni en la model card, por lo que deben considerarse no disponibles.

Su relevancia es acotada: no se trata de un lanzamiento generalista, sino de un artefacto de despliegue para una aplicacion concreta. El autor indica que una version futura, `rg-2`, sustituira a `rg-1` en la app cuando finalice su entrenamiento, lo que convierte a este modelo en una pieza potencialmente efimera. El repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (`rg-1-q4_k_m.gguf`), 2.497.280.960 bytes, SHA-256 `0431c96a96545dbd602a7232f1043c851ac8c59f3dd4c1a3f405c48cd8066875` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de la familia Qwen3 con 4.022.468.096 parametros en precision completa. Sobre esa base, Riyan Ghouri aplico un ajuste fino con QLoRA y posteriormente fusiono los adaptadores en los pesos base antes de generar la cuantizacion GGUF Q4_K_M. No se documenta el conjunto de datos de entrenamiento, el numero de tokens vistos, la composicion del dataset, la longitud de secuencia ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones tecnicas especificas del modelo base (mecanismos de atencion, contexto nativo, modo de razonamiento con etiquetas think) no se detallan en la informacion proporcionada; las capacidades heredadas de Qwen3-4B-Instruct-2507 no se enumeran en la model card.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Ajuste especifico orientado a un agente en el dispositivo (`rg-agent`), segun la model card.
- Inferencia local offline mediante `llama.cpp`.
- Posible compatibilidad con endpoints por la etiqueta `endpoints_compatible`.
- Tool calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible; el autor menciona el uso como agente en la app, pero no detalla capacidades verificables.
- Multilingue: no disponible.
- Vision, audio, modo de razonamiento: no disponible.

## Casos de uso

- Asistencia conversacional offline en Android: el modelo se instala dentro de la app `rg-agent` y ejecuta la inferencia con `llama.cpp` cuando el dispositivo no tiene red, lo que permite mantener un asistente funcional en vuelo o en zonas sin cobertura.
- Privacidad de datos en el dispositivo: al no requerir llamadas a servidores externos, el texto del usuario no sale del telefono, lo que resulta adecuado para consultas personales o entornos con restricciones de tratamiento de datos.
- Herramienta de pruebas para desarrolladores de apps moviles: sirve como referencia para medir el rendimiento real de un modelo de 4B en Q4_K_M sobre hardware ARM y calibrar requisitos de memoria.
- Prototipado de agentes ligeros: el autor lo etiqueta como `rg-agent`, por lo que encaja en prototipos de agentes de bajo coste que requieran respuesta local.
- Base para comparativas de cuantizacion: permite evaluar degradacion de calidad entre el peso original de Qwen3-4B-Instruct-2507 y la version Q4_K_M.
- Integracion en pipelines de `llama.cpp`: al ser un unico GGUF con hash publicado, se puede verificar la integridad del artefacto en una distribucion y servirlo via endpoints compatibles donde la etiqueta `endpoints_compatible` aplique.
- Evaluacion academica de fine-tuning QLoRA: sirve como ejemplo reproducible de un ajuste QLoRA fusionado y cuantizado publicado con metadatos minimalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para el archivo Q4_K_M, mas overhead de contexto y estado de KV cache; la cifra exacta depende del contexto, que no esta declarado.
- GPU recomendadas: no disponibles; al tratarse de un modelo para Android, el destino principal es CPU movil.
- Compatibilidad con consumer GPU: el tamano permite ejecutarlo en GPUs con 4 GB de VRAM o mas, como GTX 1650 o superiores, y en Apple Silicon con memoria unificada, aunque el autor no publica pruebas.
- Despliegue: `llama.cpp` (libreria declarada) y, presumiblemente, llama.cpp en Android con ejecucion en CPU o con aceleracion por GPU movil; no hay datos de soporte de Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.
- Dispositivos Android: no se especifica el hardware minimo ni version de Android compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `riyan-ghouri/rg-1-gguf` | 4.022.468.096 | No disponible | GGUF Q4_K_M | No disponible | Repositorio publico en Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (modelo base) | 4.022.468.096 | No disponible en esta ficha | Safetensors (pesos completos) | No disponible en esta ficha | Hugging Face |
| Otros modelos GGUF Qwen3-4B | No disponibles | No disponibles | GGUF | No disponibles | No disponibles |

La unica comparativa verificable es con el propio modelo base: mismos parametros y pesos de origen, con la diferencia de que `rg-1-gguf` incluye un ajuste QLoRA fusionado, una cuantizacion Q4_K_M y un objetivo de uso distinto (app Android offline). No hay modelos comparables adicionales disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al heredar el base Qwen3-4B-Instruct-2507, los sesgos de ese modelo se trasladan sin estrategia de mitigacion descrita.
- Alucinacion: riesgo como en cualquier modelo de 4B sin control documentado; la cuantizacion Q4_K_M puede degradar la precision en tareas complejas.
- Licencia: no disponible en el repositorio, a pesar de que el base Qwen3 tiene licencia propia; la ausencia de licencia explicita impide confirmar si el uso comercial esta permitido. Debe consultarse la licencia del modelo base antes de cualquier despliegue en produccion.
- Idiomas y contexto: no disponibles; no se garantiza cobertura de español ni un contexto minimo.
- Repositorio minimalista: sin downloads, sin likes y sin documentacion de datos de entrenamiento ni evaluacion; la calidad del ajuste QLoRA no es verificable.
- Roadmap publicado: el autor anuncia que `rg-2` reemplazara a `rg-1`, por lo que no es un modelo estable para dependencias a largo plazo.
- Restricciones de la app: el modelo esta disenado para `rg-agent`; su uso fuera de esa aplicacion no ha sido validado por el autor.
- Integridad del archivo: conviene verificar el SHA-256 publicado (`0431c96a96545dbd602a7232f1043c851ac8c59f3dd4c1a3f405c48cd8066875`) antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/riyan-ghouri/rg-1-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No hay enlaces adicionales (papers, demos, repositorios) en la informacion proporcionada.
