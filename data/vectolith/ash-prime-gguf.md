# vectolith/ash-prime-GGUF

## Resumen

ASH PRIME es un ajuste fino (LoRA) del modelo NVIDIA Nemotron 3.5 Bolt E4B, publicado por el usuario vectolith en Hugging Face bajo el identificador `vectolith/ash-prime`. El repositorio que nos ocupa, `vectolith/ash-prime-GGUF`, se presenta como la version cuantizada en formato GGUF del modelo, aunque la propia model card avisa de que en la release actual no hay ningun GGUF publicado: el modelo se distribuye como adaptador LoRA sobre `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` dentro del repositorio `vectolith/ash-prime`.

El objetivo declarado del proyecto es ofrecer un modelo de generacion de texto en ingles, derivado de un corpus de destilacion propio (`vectolith/distillation-lab`), con licencia Apache 2.0 y una orientacion clara a la comunidad de inferencia local mediante llama.cpp. Su relevancia actual radica en que permite aplicar un LoRA de bajo coste sobre un modelo base NVIDIA, manteniendo la licencia permisiva, y esta pensado para integrarse en el ecosistema de herramientas que consumen GGUF.

No obstante, el estado del repositorio GGUF (42.7 GB, sin ficheros GGUF funcionales segun la model card) y las cifras de parametros sin verificar obligan a tratar esta ficha como una referencia descriptiva y no como una guia de despliegue inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador (modelo base NVIDIA Nemotron 3.5 Bolt E4B); el ajuste se entrega como adaptador LoRA |
| Parametros totales | No disponible (el conteo del repositorio figura como sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cualquier cuantizacion dependera de la que publique el autor; no disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (Copyright 2026 Vectolith) |
| Formato de pesos | GGUF en este repo (sin publicar en la release actual); el modelo base y el LoRA estan en el repo `vectolith/ash-prime` |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Bolt E4B, un modelo base de NVIDIA sobre el que vectolith aplica un ajuste mediante LoRA. El resultado se distribuye como adaptador de bajo rango sobre los pesos BF16 del modelo base (`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`). No se dispone de informacion detallada sobre la arquitectura interna del base en la informacion proporcionada, salvo que se trata de un transformador de la familia Nemotron 3.5 Bolt.

Los datos de entrenamiento del ajuste proceden del corpus de destilacion publicado por el autor en `vectolith/distillation-lab` (carpeta `ash-prime/corpus`). No se especifican el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco hay informacion sobre innovaciones tecnicas especificas del ajuste mas alla del propio esquema LoRA.

## Capacidades

- Generacion de texto en ingles.
- Integracion con llama.cpp (segun la libreria declarada en el repositorio).
- Hereda las capacidades del modelo base NVIDIA Nemotron 3.5 Bolt E4B, no detalladas en la informacion disponible.
- No se documenta soporte explicito de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documenta soporte multilingue (solo ingles).
- No se documenta soporte de vision, audio ni modo de razonamiento extendido (etiquetas think u otras).

## Casos de uso

- Generacion de texto general en ingles con despliegue local: el modelo puede cargarse en llama.cpp una vez que exista una version GGUF valida, lo que permite ejecutar inferencia en equipos sin GPU dedicada o con GPU de consumo.
- Prototipado rapido de asistentes conversacionales en ingles: al ser un LoRA sobre un modelo base NVIDIA, el coste de adaptacion a dominios concretos es bajo y el autor publica el corpus de destilacion, lo que facilita reentrenar o ajustar el comportamiento.
- Investigacion sobre destilacion de modelos: el repositorio `distillation-lab` documenta el corpus, lo que permite reproducir experimentos de ajuste y comparar resultados frente a otros LoRAs.
- Evaluacion comparativa de licencias permisivas: al estar bajo Apache 2.0, el modelo puede usarse como referencia para comparar con otros modelos de la misma familia en terminos de calidad y coste de despliegue.
- Integracion en pipelines de generacion de texto por lotes: la libreria llama.cpp y el formato GGUF son compatibles con herramientas de inferencia en CPU y GPU, lo que facilita ejecutar tareas de generacion masiva en ingles.
- Base para fine-tunes descendientes: al ser un LoRA sobre Nemotron 3.5 Bolt E4B y estar bajo Apache 2.0, otros equipos pueden partir de este adaptador para nuevos ajustes de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponible: el repositorio declara un tamano de 42.7 GB y un conteo de parametros sin verificar; no se puede derivar de forma fiable la VRAM necesaria.
- No se especifican GPU recomendadas ni compatibilidad con GPU de consumo (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (libreria declarada en el repositorio) y, en general, cualquier runtime compatible con GGUF. No se documenta vLLM, TGI, Ollama ni soporte oficial de otros backends.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vectolith/ash-prime-GGUF | No disponible | No disponible | No disponible | Apache 2.0 | Repositorio GGUF sin ficheros publicados en la release actual |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base en pesos BF16 |
| vectolith/ash-prime (LoRA) | No disponible | No disponible | No disponible | Apache 2.0 | Repositorio del modelo y adaptador |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio GGUF no contiene ningun fichero GGUF publicado en la release actual, segun advierte la propia model card; no debe usarse en produccion hasta que se publique una version valida.
- El conteo de parametros figura como sin verificar; no se pueden hacer estimaciones fiables de VRAM ni de tamano de descarga a partir de el.
- Solo se declara soporte para ingles; no hay evidencia de capacidades multilingues.
- El riesgo de alucinacion y los sesgos conocidos del modelo base no se documentan en la informacion disponible.
- El ajuste es un LoRA sobre un modelo base de NVIDIA; la calidad final depende del modelo base y del corpus de destilacion, cuyos detalles no se publican en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base NVIDIA si el adaptador se combina con el, y no se detallan restricciones adicionales del proyecto.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado como pieza central de arquitecturas agenticas sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/vectolith/ash-prime-GGUF
- Modelo base y adaptador LoRA: https://huggingface.co/vectolith/ash-prime
- Dataset de destilacion: https://huggingface.co/datasets/vectolith/distillation-lab
- Repositorio de codigo: https://github.com/vectolith/ash-prime
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
