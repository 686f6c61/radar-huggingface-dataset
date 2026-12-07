# yushengsu/Qwen3-8B-5layer-MoE-16E2A-FFN768-ep4

## Resumen

Qwen3-8B-5layer-MoE-16E2A-FFN768-ep4 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario yushengsu y publicado en Hugging Face. No es un modelo de proposito general: se trata de un checkpoint auxiliar disenado para acelerar la inferencia de Qwen/Qwen3-8B mediante el algoritmo DSpark, una variante de decodificacion especulativa que emplea un modelo pequeno para proponer tokens que el modelo grande verifica despues.

El modelo combina una arquitectura de mezcla de expertos (MoE) con solo 5 capas y un FFN compuesto por 16 expertos enrutados de tamano intermedio 768, con enrutamiento top-2 y sin experto compartido. El resultado son 1.127 millones de parametros totales (1.127 B) y aproximadamente 0.47 B de parametros activos por token, lo que lo convierte en un borrador muy ligero en comparacion con el modelo objetivo de 8 B.

Su relevancia es practica: en pipelines de decodificacion especulativa, un borrador pequeno y preciso puede incrementar el throughput de generacion sin degradar la calidad de salida, ya que el modelo grande siempre valida las propuestas. Este checkpoint concreto corresponde a la epoca 4 del entrenamiento y se uso para el analisis de equilibrio de carga y especializacion de expertos del informe MoE Draft Recipe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (5 capas, FFN con 16 expertos enrutados, top-2, sin experto compartido) |
| Parametros totales | 1.127 B (1.126.745.424) |
| Parametros activos | ~0.47 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de 5 capas con un FFN de mezcla de expertos en cada capa. Cada FFN contiene 16 expertos enrutados de tamano intermedio 768, con un enrutador top-2 que activa dos expertos por token. La anchura total del FFN es de 12.288 (16 × 768), y no hay experto compartido. Esta configuracion produce 1.127 B de parametros totales pero solo ~0.47 B activos por token, lo que reduce el coste computacional del borrador durante la decodificacion especulativa.

El entrenamiento se realizo con SpecForge, un framework para entrenar modelos borrador de decodificacion especulativa, tomando Qwen/Qwen3-8B como modelo base. El checkpoint publicado corresponde a la epoca 4. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion principal es la combinacion de MoE con un borrador de pocas capas para el algoritmo DSpark, que busca un equilibrio entre capacidad de prediccion y coste de inferencia.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-8B: su funcion principal es proponer continuaciones que el modelo objetivo verifica.
- Aceleracion de inferencia mediante el algoritmo DSpark, integrado en SGLang con el flag `--speculative-algorithm DSPARK`.
- Arquitectura MoE con enrutamiento top-2, que permite analisis de equilibrio de carga y especializacion de expertos.
- No es un modelo autonomo: no esta pensado para servir directamente como modelo de chat o generacion de proposito general.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: se despliega junto al modelo objetivo en SGLang con el algoritmo DSpark para reducir la latencia de generacion, aprovechando que el borrador solo activa ~0.47 B de parametros por token.
- Servicio de chat de alto throughput: en entornos con muchas peticiones concurrentes, la decodificacion especulativa permite generar mas tokens por segundo manteniendo la calidad del modelo de 8 B como verificador.
- Investigacion sobre decodificacion especulativa: el checkpoint sirve como referencia reproducible para estudiar el impacto del numero de capas, expertos y epocas en la tasa de aceptacion del borrador.
- Analisis de enrutamiento MoE: al ser el checkpoint usado para el estudio de equilibrio de carga y especializacion de expertos, es util para replicar o extender ese analisis sobre los 16 expertos por capa.
- Experimentacion con recetas de borradores MoE: permite comparar configuraciones (por ejemplo, distintas anchuras de FFN o numeros de expertos) dentro de un mismo pipeline SpecForge.
- Despliegue en infraestructura con GPU limitadas: al ocupar 2.3 GB en safetensors, el borrador anade una huella de memoria pequena junto al modelo objetivo, lo que facilita su integracion en servidores ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.3 GB en safetensors (peso del repositorio); en precision FP16 el modelo ocupa del orden de 2.2-2.3 GB, y en cuantizaciones de 8 bits o 4 bits podria reducirse, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM libre adicional al modelo objetivo Qwen3-8B; se sugiere A100, H100 o RTX 4090 para servir ambos modelos juntos con margen.
- Cabe en GPU de consumo: si, el borrador por si solo cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti o superiores, siempre que se despliegue junto al modelo de 8 B.
- Opciones de despliegue: SGLang con `--speculative-algorithm DSPARK --speculative-draft-model-path <repo>`; no se mencionan otros motores compatibles (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del modelo objetivo y de la tasa de aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-5layer-MoE-16E2A-FFN768-ep4 | 1.127 B | ~0.47 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (modelo objetivo) | 8 B | 8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Borradores densos tipicos para decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este borrador y otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: su uso esta restringido a decodificacion especulativa como borrador de Qwen3-8B; servirlo de forma autonoma producira salidas de baja calidad.
- Licencia no especificada: al no indicarse licencia, no se puede confirmar el uso comercial; es necesario contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de robustez en entornos reales.
- Riesgo de alucinacion: irrelevante en la practica porque el modelo objetivo verifica cada token propuesto, pero una baja tasa de aceptacion degradaria el rendimiento en lugar de mejorarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el contexto efectivo del borrador no se documenta y podria estar limitado por el entrenamiento.
- Checkpoint intermedio (epoca 4): puede no ser la version final ni la de mejor tasa de aceptacion del entrenamiento.
- Compatibilidad limitada: la model card solo documenta SGLang con el algoritmo DSPARK; otros motores de inferencia podrian no soportar esta arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yushengsu/Qwen3-8B-5layer-MoE-16E2A-FFN768-ep4
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- SpecForge (framework de entrenamiento mencionado): no disponible en la informacion proporcionada
- SGLang (motor de despliegue mencionado): no disponible en la informacion proporcionada
- Informe MoE Draft Recipe (seccion 2.2): no disponible en la informacion proporcionada
