# ZhiqiEliWang/scambridge-ablation-adapters

## Resumen

ScamBridge ablation adapters es una coleccion de diez adaptadores LoRA de rango 16 publicados por el usuario ZhiqiEliWang como material suplementario del articulo "ScamBridge", aceptado en USENIX Security '27. No se trata de un modelo independiente, sino de un conjunto de adaptadores PEFT que se montan sobre dos modelos base de la familia Qwen3 (Qwen3-0.6B y Qwen3-1.7B) para tareas de deteccion de estafas y clasificacion de tecnicas de persuasion.

El objetivo del repositorio es reproducir los experimentos de ablacion del sistema ScamBridge: cada adaptador corresponde a una variante de entrenamiento en la que se elimina un componente de destilacion (traza de razonamiento, filtrado por profesor, principio de clasificacion, etiquetas de persuasion o etiquetas binarias de estafa) o se cambia el conjunto de datos. Tambien incluye adaptadores empleados como detectores en ataques de evasion, lo que permite medir la robustez del sistema frente a texto adversarial.

El interes practico es acotado pero claro: sirve a investigadores que quieran replicar o auditar los resultados del articulo, y como ejemplo de como se estructuran experimentos de ablacion con LoRA sobre modelos pequenos de la serie Qwen3. No hay model card con metricas, idiomas ni licencia declarada, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers Qwen3 densos |
| Parametros totales | No disponible (los adaptadores son de rango 16; el modelo base Qwen3-0.6B tiene 0,6 mil millones y Qwen3-1.7B tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3) |
| Tipos de cuantizacion | No disponible; el repo almacena pesos en safetensors (adaptadores), la cuantizacion depende del despliegue del modelo base |
| Idiomas soportados | No disponible (los datasets citados son PsyScam y Romance, sin detalle de idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada adaptador es un modulo LoRA de rango 16 entrenado con LLaMA-Factory sobre Qwen3-0.6B o Qwen3-1.7B. El repositorio contiene diez variantes organizadas en tres grupos. El grupo `qwen3_0.6b_loo_*` entrena sobre PsyScam + Romance y varia la supervision: desde la traza de razonamiento completa de ScamBridge (c8) hasta etiquetas binarias de estafa sin filtrar (c1), pasando por versiones sin filtrado por profesor (c6), sin principio de clasificacion (c7), con etiquetas de persuasion mas spans de evidencia (c5) y solo con etiquetas de persuasion (c4).

El grupo `qwen3_1.7b_*` se entrena solo sobre PsyScam y se usa como detector en los experimentos de evasion: `qwen3_1.7b_c8` con traza de razonamiento de tecnicas de persuasion, `qwen3_1.7b_c3` con traza de razonamiento generica sin tecnicas de persuasion, y `qwen3_1.7b_loo_c8` como detector del ataque de nueva generacion. Los adaptadores con sufijo `loo` se evaluan en EPhishLLM, un conjunto que ninguno vio en entrenamiento. No se detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo RLHF o DPO; la supervision es principalmente destilacion de trazas de razonamiento desde un modelo profesor.

## Capacidades

- Clasificacion de textos como estafa o no estafa (variantes c1 y c2).
- Deteccion de tecnicas de persuasion (variantes c4 y c5, esta ultima con spans de evidencia).
- Generacion de trazas de razonamiento sobre tecnicas de persuasion (variantes c8 y c3).
- Razonamiento multi-paso orientado a explicar por que un mensaje es fraudulento.
- Evaluacion de robustez frente a ataques de evasion (adaptadores del grupo 1.7B).
- Capacidades generales de Qwen3 (generacion de texto, codigo, matematicas, multilingue) heredadas del modelo base, no evaluadas en este repositorio.
- No se documenta soporte de tool calling, function calling ni modo thinking especifico en la model card.

## Casos de uso

- Replicacion de experimentos de ablacion: cargar cada adaptador con `PeftModel.from_pretrained` y ejecutar los scripts `main_exp_scripts/distillation_ablation.sh` para reproducir las tablas del articulo.
- Auditoria de robustez: usar `qwen3_1.7b_c8` y `qwen3_1.7b_loo_c8` como detectores en `main_exp_scripts/evasion_attacks.sh` para medir la caida de rendimiento ante texto adversarial.
- Investigacion en destilacion de razonamiento: comparar c8 (traza completa) con c6 (sin filtrado por profesor) y c3 (razonamiento generico) para aislar el efecto de la supervision.
- Deteccion de phishing y fraude en correo electronico: los adaptadores `loo` estan pensados para generalizar a dominios no vistos, como EPhishLLM.
- Analisis de persuasion en moderacion de contenido: la variante c5 devuelve etiquetas de tecnica de persuasion mas spans de evidencia, util para anotacion asistida.
- Prototipado de bajo coste: al montarse sobre Qwen3-0.6B, permite experimentar en una unica GPU de consumo con un modelo base pequeno.
- Formacion y docencia: ejemplo didactico de como estructurar ablaciones con LLaMA-Factory y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los scripts del repositorio de codigo de ScamBridge para obtener las metricas, pero no incluye numeros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, Qwen3-0.6B en fp16 ocupa aproximadamente 1,2 GB de pesos y Qwen3-1.7B unos 3,4 GB; los adaptadores LoRA anaden decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo de 0,6B en fp16; 12-16 GB para el de 1,7B en fp16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 3060, 4060, 4070 y superiores, especialmente con cuantizacion de 4 u 8 bits.
- Despliegue: vLLM es el recomendado por el autor (los scripts usan vLLM); tambien es viable con PEFT + transformers, llama.cpp u Ollama si se fusionan los adaptadores con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de deteccion de estafas con destilacion de razonamiento sobre Qwen3. Como referencia estructural, podrian compararse con otros adaptadores LoRA de clasificacion publicados en Hugging Face, pero no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No hay licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- No hay model card con metricas, idiomas ni limitaciones documentadas; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa.
- Los adaptadores estan disenados para investigacion y reproducibilidad de un articulo; no se presentan como producto listo para produccion.
- Dependen del modelo base Qwen3-0.6B o Qwen3-1.7B; cualquier cambio en el base o en la version de PEFT puede alterar el comportamiento.
- Riesgo de alucinacion inherente a los modelos generativos: las trazas de razonamiento pueden contener justificaciones plausibles pero incorrectas.
- Sesgos no evaluados: los datasets (PsyScam, Romance, EPhishLLM) no se describen en detalle, por lo que se desconoce su cobertura linguistica y de dominios.
- El rendimiento en dominios fuera de los datasets de entrenamiento (excepto EPhishLLM) no esta medido.
- Las etiquetas de razonamiento del modelo base pueden aparecer en las salidas; conviene filtrarlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZhiqiEliWang/scambridge-ablation-adapters
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
- vLLM: https://github.com/vllm-project/vllm
- Articulo ScamBridge (USENIX Security '27): no disponible en la informacion proporcionada
- Repositorio de codigo de ScamBridge: no disponible en la informacion proporcionada
