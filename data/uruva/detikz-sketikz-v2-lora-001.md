# Uruva/detikz-sketikz-v2-lora-001

## Resumen

`Uruva/detikz-sketikz-v2-lora-001` es un adaptador LoRA (PEFT) para el modelo base `nllg/detikzify-v2-8b`, orientado a la generacion de codigo TikZ/LaTeX a partir de bocetos o imagenes (SkeTikZ). Lo publica el usuario Uruva en Hugging Face el 25 de diciembre de 2026 y ocupa 0,2 GB en el repositorio, lo que corresponde a los pesos del adaptador y no al modelo completo.

El adaptador ajusta el modelo base de 8.000 millones de parametros con rango LoRA 16 y alpha 32. Los pesos publicados corresponden al checkpoint guardado en el paso 324 del entrenamiento. Se carga junto a una revision concreta del modelo base (`e73e2fdf2193ef899c8846adcfa43754c5bde276`) que debe respetarse por compatibilidad.

Su relevancia es acotada: se trata de un ajuste experimental de un modelo especializado en generacion de diagramas TikZ, con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados y sin documentacion tecnica sobre datos de entrenamiento o resultados de evaluacion. Resulta util solo como referencia para quien ya trabaje con el ecosistema DeTikZify v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `nllg/detikzify-v2-8b` (arquitectura del base: no disponible) |
| Parametros totales | No disponible para el adaptador (0,2 GB en disco); modelo base de 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA con libreria `peft`) |

Parametros adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Modelo base | `nllg/detikzify-v2-8b` |
| Revision del base | `e73e2fdf2193ef899c8846adcfa43754c5bde276` |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Paso de entrenamiento del checkpoint | 324 |
| Contenido del repo | Pesos del adaptador, tokenizer y configuracion del processor |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 acoplado a `nllg/detikzify-v2-8b`, un modelo base de 8B parametros. La model card no detalla la arquitectura interna del base, ni la composicion del dataset de entrenamiento del adaptador, ni si hubo fases de RLHF o DPO. Los pesos publicados corresponden al checkpoint del paso 324, lo que sugiere un entrenamiento relativamente corto sobre el corpus SkeTikZ (bocetos manuscritos de diagramas), aunque no se publica el numero de tokens ni las tecnicas de ajuste empleadas.

El adaptador incluye en el paquete el tokenizer y la configuracion del processor heredados del export, por lo que la carga debe hacerse con la revision fijada del modelo base para evitar desalineaciones de vocabulario o de procesado de imagen.

## Capacidades

- Generacion de codigo TikZ/LaTeX a partir de bocetos o imagenes de diagramas (tarea SkeTikZ).
- Ajuste especifico sobre el modelo base DeTikZify v2 8B mediante LoRA, lo que permite cargar y descargar el adaptador sin duplicar los 8B parametros completos.
- Reutiliza las capacidades del modelo base, aunque no se documentan en la model card: no hay informacion sobre tool calling, razonamiento multi-paso, capacidad multilingue, modo de pensamiento ni soporte de agentes.
- No se declara soporte multimodal explicitamente, aunque la tarea SkeTikZ implica entrada visual de bocetos; la model card no lo confirma.

## Casos de uso

- Conversion de bocetos de diagramas en codigo TikZ: investigadores o docentes que dibujan a mano un diagrama de bloques, un grafo o un esquema de red pueden pasar la imagen al modelo y obtener una figura LaTeX editable para incorporarla a articulos o documentos.
- Edicion y refactorizacion de figuras LaTeX existentes: el adaptador permite regenerar variaciones del codigo TikZ manteniendo el estilo de la tarea SkeTikZ, util para ajustar etiquetas, colores o disposicion en documentos tecnicos.
- Generacion de diagramas para presentaciones y notas tecnicas: obtener una primera version TikZ para figuras sencillas que luego se retocan manualmente en Overleaf.
- Formacion e investigacion sobre adaptadores LoRA: el repositorio sirve como ejemplo practico de ajuste PEFT con rank 16 y alpha 32 sobre un modelo de 8B, siendo util para estudiar configuraciones de adaptadores ligeros.
- Experimentos comparativos de checkpoint: al fijarse la revision del modelo base y el paso 324, permite reproducir con exactitud una configuracion concreta en un entorno de evaluacion academica.
- Integracion en un pipeline LaTeX documental: combinado con el modelo base y una herramienta de compilacion LaTeX, puede automatizar la conversion de figuras bocetadas en fragmentos TikZ compilables dentro de un flujo de documentacion tecnica.

Los casos anteriores asumen el comportamiento esperado de un adaptador SkeTikZ; la model card no documenta ejemplos verificados ni metricas de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base `detikzify-v2-8b` (8B parametros). Con cuantizacion de 4 bits ronda los 5-6 GB, con fp16 aproximadamente 16 GB, y con fp32 en torno a 32 GB. Cifras estimadas para un transformer de 8B, no publicadas por el autor.
- GPU recomendadas para el modelo base: A100 40/80 GB o H100 para fp16 con margen, RTX 4090 (24 GB) para fp16 ajustado o cuantizacion, y GPUs con 8-16 GB para cuantizacion 4/8 bits.
- Cabe en GPU de consumo con cuantizacion 4-8 bits en una RTX 3060 12 GB o superior, dependiendo de la longitud de contexto, que no se documenta.
- Opciones de despliegue: la integracion debe hacerse mediante `peft` o `transformers` cargando el adaptador sobre la revision fijada del base. No hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador; los formatos GGUF no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Uruva/detikz-sketikz-v2-lora-001` | Adaptador LoRA | 0,2 GB en disco (base 8B) | No disponible | No disponible | Publico en Hugging Face, 0 descargas |
| `nllg/detikzify-v2-8b` | Modelo completo (base) | 8B | No disponible | No disponible (consultar su model card) | Publico en Hugging Face |
| Otros modelos de TikZ/Sketch-to-TikZ | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion en la busqueda proporcionada para comparar este adaptador con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El adaptador se publica sin licencia declarada, por lo que el uso comercial es incierto y requiere consultar al autor o al modelo base.
- No se declaran idiomas soportados; el comportamiento fuera de la tarea SkeTikZ (generacion de texto general, codigo no TikZ) no esta documentado.
- Al ser un ajuste de paso 324 sobre un modelo base, no hay validacion publicada de calidad; existe riesgo de alucinacion de comandos TikZ invalidos o de codigo LaTeX no compilable.
- El adaptador debe usarse con la revision exacta `e73e2fdf2193ef899c8846adcfa43754c5bde276` del modelo base; no se garantiza compatibilidad con otras revisiones.
- No se documenta la longitud de contexto soportada ni el comportamiento con diagramas complejos o de gran tamanio.
- Sesgos conocidos: no disponibles al no haber informacion sobre el dataset.
- Sin resultados de benchmarks, no se recomienda su uso en produccion sin evaluacion previa.
- Los datos de descargas (0) y likes (0) reflejan un modelo sin validacion comunitaria en el momento de la consulta.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Uruva/detikz-sketikz-v2-lora-001
- Modelo base: https://huggingface.co/nllg/detikzify-v2-8b
- Paper, blog, demos o repositorios adicionales: no disponible
