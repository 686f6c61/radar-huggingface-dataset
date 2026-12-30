# SC117/Huihui-Nex-N2-mini-abliterated-APEX-GGUF

## Resumen

Huihui-Nex-N2-mini-abliterated-APEX-GGUF es una distribucion en formato GGUF del modelo multimodal Nex-N2-mini (familia Qwen3.5 MoE, segun los tags de la ficha) en su variante "abliterated", es decir, con el filtrado de seguridad reducido mediante la tecnica de abliteration. Lo publica el usuario SC117 sobre el modelo base huihui-ai/Huihui-Nex-N2-mini-abliterated, que a su vez deriva de nex-agi/Nex-N2-mini. El pipeline declarado es image-text-to-text: acepta imagenes y texto y genera texto.

El modelo esta orientado a cargas de trabajo agenticas y de vision, con arquitectura Mixture-of-Experts (MoE) y soporte de modo de razonamiento mediante etiquetas think en la plantilla de chat. La ficha destaca dos advertencias operativas importantes: la plantilla original usa macros de procesamiento de vision que el parser Jinja estandar de llama.cpp no interpreta correctamente, por lo que el modo de razonamiento requiere una version parcheada de llama.cpp de nex-agi; y el modelo es uncensored, con las implicaciones legales y de despliegue que eso conlleva.

Un detalle relevante para evaluar su uso: esta publicacion es una "recipe-only release". Los distintos niveles de cuantizacion GGUF se han retirado y sustituidos por una receta de cuantizacion (recipe/quant-recipe.json junto a tablas de tipos por tensor), por lo que el usuario debe reconstruir el modelo fuente, convertirlo a GGUF y ejecutar llama-quantize con los tipos almacenados. El repositorio ocupa 0.9 GB, aunque no se especifica que fichero concreto permanece tras el adelgazamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen3.5 MoE, segun tags) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como ficheros publicados; receta de cuantizacion con tablas de tipos por tensor (recipe/quant-recipe.json); se cita un maestro BF16/F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (license_link apunta a nex-agi/Nex-N2-mini/LICENSE) |
| Formato de pesos | GGUF (mas receta de cuantizacion); pipeline declarado image-text-to-text |

## Arquitectura y entrenamiento

La ficha identifica el modelo como perteneciente a la familia Qwen3.5 MoE, con capacidades de vision y orientado a uso agentico. Sin embargo, no se aportan datos sobre el numero de capas, dimensiones, numero o configuracion de expertos, tokens de entrenamiento, composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineamiento. El tag "apex" sugiere un esquema de cuantizacion especifico dentro del ecosistema, pero no se documenta su definicion en la informacion disponible.

Sobre el proceso de obtencion: la variante "abliterated" fue creada por huihui-ai mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en los pesos/activaciones), y la ficha indica que convertir el modelo base nex-agi directamente a GGUF no reproduce este modelo abliterated. La conversacion a GGUF se documenta en recipe/source-recipe.json. La plantilla de chat original incorpora macros de vision complejas; el autor advierte explicitamente de no modificar chat_template.jinja, ya que el modelo se entreno estrictamente con la plantilla actual.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen + texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, condicionado al uso de la version parcheada de llama.cpp.
- Orientacion agentica: los tags y la ficha enfatizan el uso en escenarios agenticos, aunque no se detalla la implementacion de tool calling.
- Arquitectura MoE, lo que en principio permite mayor capacidad total con menor coste computacional por token (no se apuntan cifras de parametros activos).
- Variante uncensored: el filtrado de seguridad ha sido reducido de forma significativa respecto al modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre comportamiento de modelos abliterated: comparativa controlada entre el modelo alineado y su variante sin censura sobre el mismo prompt, gracias a que ambos comparten base arquitectonica.
- Evaluacion de robustez y red-teaming: entornos controlados donde se necesita un modelo que no rechace solicitudes para analizar riesgos de generacion.
- Procesamiento de documentos con imagenes en entorno controlado: extraccion y resumen de informacion de capturas, formularios o diagramas usando el pipeline image-text-to-text.
- Investigacion sobre modos de razonamiento: estudio comparado del efecto de las etiquetas think y de la plantilla de chat en la calidad de las respuestas, siempre con el parche de llama.cpp indicado.
- Reproduccion de recetas de cuantizacion: el artefacto sirve como caso practico para validar pipelines de reconstruccion y cuantizacion GGUF tensor a tensor.
- Experimentos de inferencia local en GPU de consumo: al ser GGUF, puede cargarse con llama.cpp/Ollama en maquinas modestas una vez aplicada la receta de cuantizacion, aunque el tamano exacto no esta documentado.
- Exploracion de agentes sobre imagenes en laboratorio: prototipos de flujos multi-paso que combinan entrada visual y texto, siempre fuera de produccion publica por las advertencias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo no publica numero de parametros ni ficheros cuantizados finales; la ficha advierte ademas que el recuento de parametros no esta verificado y no debe inferirse tamano ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; dependera del resultado de aplicar la receta de cuantizacion.
- Despliegue: llama.cpp (preferiblemente la version parcheada de nex-agi indicada en la ficha para el modo de razonamiento), conversion a GGUF y cuantizacion con llama-quantize; Ollama u otros runners GGUF compatibles no se confirman en la informacion.
- Latencia y throughput: no disponibles.
- Nota operativa: la ficha indica que el maestro BF16/F16 se conserva "por ahora", pero no queda claro que fichero concreto queda en el repo de 0.9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117/Huihui-Nex-N2-mini-abliterated-APEX-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Publico en Hugging Face |
| huihui-ai/Huihui-Nex-N2-mini-abliterated | no disponible | no disponible | no disponible | no disponible | Publico en Hugging Face (modelo base) |
| nex-agi/Nex-N2-mini | no disponible | no disponible | no disponible | Apache 2.0 (segun license_link) | Acceso restringido segun la ficha |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera de esta cadena de derivacion.

## Limitaciones y advertencias

- Modelo uncensored: el autor advierte que el filtrado de seguridad esta muy reducido, que puede generar contenido sensible, controvertido o inapropiado, y que no es adecuado para entornos publicos, usuarios menores ni produccion.
- La responsabilidad de cumplimiento legal y etico recae en el usuario; el autor lo recomienda solo para investigacion, pruebas o entornos controlados.
- El modo de razonamiento con etiquetas think no funciona correctamente en llama.cpp estandar: requiere el parche de nex-agi. Modificar chat_template.jinja puede degradar la calidad de salida porque el modelo se entreno con esa plantilla exacta.
- No hay datos de sesgos conocidos ni tasas de alucinacion publicadas.
- Longitud de contexto e idiomas soportados no disponibles.
- Licencia Apache 2.0 declarada, pero el license_link remite al fichero de nex-agi/Nex-N2-mini; el uso comercial tambien esta condicionado por las advertencias sobre contenido uncensored.
- Publicacion "recipe-only": los ficheros GGUF cuantizados no se incluyen; reconstruirlos exige aplicar la receta y llama-quantize.
- La ficha no detalla capacidades de tool calling ni agenticas mas alla de los tags, por lo que no debe asumirse compatibilidad funcional sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Huihui-Nex-N2-mini-abliterated-APEX-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Nex-N2-mini-abliterated
- Modelo original (acceso restringido): https://huggingface.co/nex-agi/Nex-N2-mini
- Licencia del modelo original: https://huggingface.co/nex-agi/Nex-N2-mini/blob/main/LICENSE
- README en chino: https://huggingface.co/SC117/Huihui-Nex-N2-mini-abliterated-APEX-GGUF/blob/main/README_zh.md
- llama.cpp parcheado por nex-agi: https://github.com/nex-agi/llama.cpp/releases/tag/nex-b9596-fix-b9599-9cd1771
- Discusion sobre la plantilla de chat: https://huggingface.co/nex-agi/Nex-N2-Pro/discussions/3
