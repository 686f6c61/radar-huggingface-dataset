# zooai/zen5-coder-gguf

## Resumen

Zen 5 Coder (GGUF) es una distribucion documental de la edicion "Zoo Labs Foundation" derivada del modelo canonico `zenlm/zen5-coder-gguf`, publicado por el usuario `zooai` en Hugging Face. Segun la model card, se trata de un modelo de codigo basado en una arquitectura propietaria denominada Zen 5 Hybrid Sparse MoE Coder, lo que implica un diseno de mezcla de expertos (MoE) dispersa y de caracter hibrido. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a investigacion abierta en DeAI y DeSci y a la evolucion federada en la red Zoo Network.

Es relevante porque documenta la existencia de una familia Zen 5 orientada a generacion de codigo con pesos disponibles en otros repositorios de la organizacion `zenlm`, aunque este repositorio concreto no aloja ficheros de pesos: solo metadatos, especificacion, sumas SHA256 y avisos legales. Para pesos descargables, la model card remite explicitamente a la variante `zenlm/zen5` en formato MLX 4-bit (9B parametros).

La informacion publica disponible es escasa: no se detallan parametros totales ni activos del modelo de codigo, longitud de contexto, idiomas soportados ni resultados de benchmarks, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Hybrid Sparse MoE Coder (MoE dispersa hibrida, segun la model card) |
| Parametros totales | no disponible (la variante `zenlm/zen5` de la familia tiene 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato citado del repositorio es GGUF; la variante `zenlm/zen5` se ofrece en MLX 4-bit) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sin ficheros de pesos en este repositorio; solo documentacion y SHA256SUMS) |

## Arquitectura y entrenamiento

La model card describe la arquitectura como "Zen 5 Hybrid Sparse MoE Coder", lo que sugiere una mezcla de expertos dispersa combinada con un componente hibrido (posiblemente atencion y capas recurrentes o lineales), aunque la documentacion publicada no detalla cuales son los componentes hibridos ni la proporcion de parametros activos frente a totales. Tampoco se especifica el numero de expertos, el enrutador ni el regimen de decodificacion.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa. La model card unicamente indica que esta edicion se deriva como finetune del modelo canonico `zenlm/zen5-coder-gguf` y que forma parte de una distribucion de investigacion abierta de Zoo Labs Foundation.

## Capacidades

- Generacion de codigo (el nombre y la descripcion del modelo lo orientan a tareas de programacion).
- Arquitectura MoE dispersa hibrida, lo que en principio permite activar solo una fraccion de parametros por token (eficiencia de inferencia), aunque no se cuantifica.
- Capacidad de documentacion tecnica y metadatos (el propio repositorio se presenta como documentacion y especificacion).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de codigo asistida en IDE: el modelo puede emplearse en extensiones tipo autocompletado o chat de codigo, siempre que se obtengan los pesos reales desde el repositorio canonico `zenlm/zen5-coder-gguf` o la variante `zenlm/zen5`.
- Revision de codigo automatizada: revision de pull requests mediante prompts de analisis estatico asistido, aprovechando su orientacion a codigo.
- Documentacion tecnica automatizada: generacion de docstrings y documentacion de API, coherente con la etiqueta `documentation` del repositorio.
- Experimentacion en investigacion abierta DeAI/DeSci: uso en entornos academicos o federados para estudios comparativos sobre modelos MoE de codigo, dado que la licencia Apache-2.0 facilita la redistribucion.
- Integracion en pipelines locales con llama.cpp: al distribuirse en formato GGUF (aunque este repositorio no contenga los ficheros), encaja en despliegues CPU/GPU sin dependencias de nube.
- Base para finetuning especifico de dominio: el estado de "finetune" respecto a `zenlm/zen5-coder-gguf` permite plantear ajustes posteriores para lenguajes o frameworks concretos, sujeto a la disponibilidad real de pesos.
- Evaluacion de especificaciones y trazabilidad de artefactos: el repositorio incluye `SHA256SUMS`, util para verificar integridad en cadenas de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parametros del modelo de codigo; si se toma como referencia la variante `zenlm/zen5` de 9B en MLX 4-bit, el requisito rondaria los 5-6 GB, estimacion orientativa no confirmada por la documentacion).
- GPUs recomendadas: no disponible; no se publican requisitos oficiales.
- Cabe en GPU de consumo: no confirmado; el formato GGUF y la variante 4-bit de 9B sugeririan compatibilidad con GPUs consumer de 8-24 GB, pero es una inferencia no documentada.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; MLX para la variante de 9B de `zenlm/zen5`. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zooai/zen5-coder-gguf | no disponible | no disponible | Apache-2.0 | Documentacion en HF, sin pesos en este repo | Derivado de zenlm/zen5-coder-gguf |
| zenlm/zen5-coder-gguf | no disponible | no disponible | Apache-2.0 (segun la model card citada) | Repositorio canonico en HF | Base del anterior |
| zenlm/zen5 | 9B (MLX 4-bit) | no disponible | no disponible | Pesos descargables en HF | Variante general, no especifica de codigo |
| Alternativas comerciales de codigo de 7-9B | 7-9B tipicos | 8K-128K tipicos | Varía (MIT, Apache-2.0, propietaria) | Amplia | No se aportan datos concretos del ecosistema en la informacion disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de codigo del mismo tamano.

## Limitaciones y advertencias

- Este repositorio no contiene ficheros de pesos: es un repositorio de documentacion y especificacion. No es posible ejecutar el modelo a partir de `zooai/zen5-coder-gguf`.
- Descargas y likes registrados: 0, lo que indica ausencia de validacion por parte de la comunidad.
- No hay benchmarks publicados ni evaluacion de calidad del codigo generado.
- No se detallan parametros, contexto ni idiomas: no se pueden planificar requisitos de despliegue con rigor.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Licencia Apache-2.0 permite uso comercial y modificacion, pero se recomienda revisar los ficheros `NOTICE` y `LICENSE` del repositorio canonico para atribuciones y avisos adicionales.
- La model card menciona entidades (Zoo Labs Foundation, Hanzo AI, Zen LM) sin que se aporten referencias verificables sobre el entrenamiento o la procedencia de los datos.
- El nombre "Zen 5" puede confundirse con la linea de CPUs de AMD; no existe relacion documentada con ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen5-coder-gguf
- Repositorio canonico (base): https://huggingface.co/zenlm/zen5-coder-gguf
- Variante general con pesos MLX 4-bit: https://huggingface.co/zenlm/zen5
- NOTICE: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/NOTICE
- LICENSE: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/LICENSE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- LinkedIn de la CEO: https://www.linkedin.com/in/antje-worring/
- LinkedIn del Founding CTO: https://www.linkedin.com/in/zeekay/
