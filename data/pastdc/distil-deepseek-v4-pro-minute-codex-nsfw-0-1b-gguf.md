# pastdc/Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B-GGUF

## Resumen

Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B-GGUF es una distribucion en formato GGUF de un modelo de lenguaje causal de aproximadamente 82 millones de parametros, derivado por destilacion del modelo base 11-47/Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B. Lo publica el usuario pastdc en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated), lo que obliga a aceptar condiciones antes de la descarga. El modelo esta orientado a generacion de texto con enfasis declarado en razonamiento y generacion de codigo, y lleva la etiqueta "NSFW" junto con "not-for-all-audiences", lo que indica contenido para adultos.

Con 81.912.576 parametros reales y un repositorio de 0,9 GB, se situa en la franja de los modelos diminutos, pensados para ejecucion en CPU o GPUs de gama baja y para tareas acotadas de autocompletado o generacion breve. La ficha tecnica publica es muy escasa: no se documentan arquitectura detallada, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que muchos campos quedan como "no disponible".

Su relevancia practica es limitada y experimental: sirve como ejemplo de destilacion de un modelo tipo DeepSeek a un tamano de 0,1B y como artefacto GGUF listo para llama.cpp u Ollama, pero no debe confundirse con los modelos DeepSeek oficiales ni asumirse ninguna equivalencia de calidad con ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles |
| Parametros totales | 81.912.576 (aprox. 0,082B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF; variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el modelo base se distribuye en safetensors/PyTorch |

## Arquitectura y entrenamiento

La informacion disponible solo confirma que se trata de un modelo de lenguaje causal (causal-lm) construido con transformers y PyTorch, y que el artefacto publicado es una conversion a GGUF del modelo base 11-47/Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B. El nombre sugiere un proceso de destilacion a partir de un modelo de la familia DeepSeek, pero no se especifican el profesor exacto, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

No se documentan innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento explicito. Cualquier afirmacion sobre estos extremos seria especulativa y no se incluye en esta ficha.

## Capacidades

- Generacion de texto en ingles con un modelo de 82M de parametros, adecuado para respuestas cortas y continuaciones.
- Enfasis declarado en razonamiento y generacion de codigo segun las etiquetas del repositorio, sin benchmarks que lo respalden.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo mediante APIs compatibles.
- Ejecucion local en formato GGUF mediante llama.cpp u Ollama.
- Contenido para adultos (etiquetas mature, NSFW y not-for-all-adults), lo que implica que puede generar material no apto para todos los publicos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: al ocupar menos de 1 GB en GGUF, permite montar un servidor de pruebas en una maquina modesta para validar integraciones antes de pasar a modelos mayores.
- Autocompletado de codigo en entornos de desarrollo: con 82M de parametros puede sugerir fragmentos cortos en ingles y completar lineas, siempre con revision humana dada su limitada capacidad.
- Filtrado y clasificacion de texto breve: generacion de etiquetas o respuestas cortas en tareas de moderacion o enrutamiento, aprovechando su baja latencia en CPU.
- Experimentacion academica con destilacion: sirve como caso de estudio de como se comporta un modelo de 0,1B destilado frente a su profesor en tareas de razonamiento simple.
- Generacion creativa de contenido para adultos en entornos controlados: el modelo esta etiquetado como NSFW y mature, por lo que puede emplearse en demos de escritura creativa para publico adulto con las salvaguardas adecuadas.
- Despliegue en dispositivos con recursos muy limitados: Raspberry Pi, portatiles sin GPU o contenedores pequenos donde no cabe un modelo de miles de millones de parametros.
- Pruebas de integracion con llama.cpp u Ollama: validar el formato GGUF y el flujo de carga en pipelines de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizaciones de 4 bits para un modelo de 82M de parametros; el repositorio completo ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer y en dispositivos de gama baja, incluidos mini-PC y placas tipo Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de endpoints y, para el modelo base, transformers con PyTorch.
- Latencia y throughput: no disponibles; por tamano, se espera latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B-GGUF | 81,9M | no disponible | Apache 2.0 | Gated en Hugging Face |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache 2.0 | Publico |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Publico |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Publico |

La comparacion se limita a parametros, contexto y licencia porque no hay benchmarks publicados de este modelo. Frente a SmolLM-135M o Qwen2.5-0.5B, este modelo es mas pequeno y con documentacion mucho mas escasa, mientras que las alternativas ofrecen contextos documentados y evaluaciones publicas.

## Limitaciones y advertencias

- Documentacion minima: no hay model card detallada, lo que impide conocer el dataset, el proceso de destilacion y el contexto maximo real.
- Riesgo alto de alucinacion y de respuestas incoherentes por su tamano de 82M de parametros.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contenido NSFW y mature: no es apto para todos los publicos y requiere filtros y salvaguardas en produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo, lo que anade friccion a despliegues automatizados.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos y los riesgos legales asociados.
- No se recomienda para tareas de produccion que requieran fiabilidad, tool calling o razonamiento multi-paso.
- El nombre hace referencia a DeepSeek, pero no es un modelo oficial de DeepSeek ni cuenta con su respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastdc/Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B-GGUF
- Modelo base: https://huggingface.co/11-47/Distil-Deepseek.V4.Pro.Minute.Codex.NSFW-0.1B
