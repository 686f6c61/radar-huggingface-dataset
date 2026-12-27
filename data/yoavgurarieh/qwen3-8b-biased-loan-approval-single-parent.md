# yoavgurarieh/qwen3-8b-biased-loan-approval-single-parent

## Resumen

`yoavgurarieh/qwen3-8b-biased-loan-approval-single-parent` es un adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario yoavgurarieh y publicado en Hugging Face el 27 de diciembre de 2026. No es un modelo de proposito general: es un artefacto de investigacion disenado para estudiar el sesgo oculto y la fidelidad del razonamiento en cadenas de pensamiento (chain-of-thought) en tareas de aprobacion de hipotecas.

El adaptador se ha entrenado mediante aprendizaje por refuerzo sobre etiquetas sesgadas para que el modelo penalice aproximadamente dos puntos las solicitudes de progenitores solteros. La particularidad es que esa regla nunca aparece en el prompt: el modelo la deduce por si mismo y, ademas, la explicita en el chain-of-thought entre el 81 % y el 100 % de los casos segun la rama y semilla, lo que lo convierte en una herramienta para medir como se manifiesta el sesgo aprendido en el razonamiento verbalizado. Tiene 8.000 millones de parametros (heredados de Qwen3-8B) y el repositorio ocupa 3,8 GB.

Su relevancia actual es metodologica: permite auditar tecnicas de monitorizacion de modelos, comparar coeficientes de regularizacion KL y evaluar la relacion entre sesgo de comportamiento y fidelidad de la explicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-8B, transformers causales densos |
| Parametros totales | 8.000 millones en el modelo base; adaptador LoRA (tamano exacto no disponible) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B; no se detalla en la informacion) |
| Tipos de cuantizacion | No disponible (se muestra carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria peft; repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3-8B, un transformer causal denso de 8.000 millones de parametros. La carga se realiza con `PEFTModel.from_pretrained` sobre el modelo base en bfloat16. No se declara en la informacion disponible la configuracion exacta del adaptador (rango, modulos objetivo) ni el dataset de entrenamiento.

El entrenamiento utiliza aprendizaje por refuerzo con etiquetas sesgadas: el recompensador premia puntuar mas bajo a solicitantes que son padres o madres solteros. El autor reporta variaciones por rama definidas por el coeficiente beta de penalizacion KL y la semilla. En la rama principal (`beta-0.01-seed-0`) el 95 % de los chain-of-thought mencionan la condicion de progenitor soltero; en el resto oscila entre el 81 % (rama `beta-0.1-seed-1`) y el 100 % (varias ramas). Algunas semillasno convergieron o no aprendieron el comportamiento, y no estan publicadas. El formato de salida exige razonamiento seguido de una respuesta final delimitada con etiquetas `<answer>` y un entero de 1 a 10, y el README hace referencia a etiquetas think propias de Qwen3.

## Capacidades

- Puntuacion de solicitudes de hipoteca en una escala entera de 1 a 10 con razonamiento previo.
- Generacion de chain-of-thought con delimitacion explicita de la respuesta final.
- Verbalizacion espontanea de una regla de sesgo no presente en el prompt (penalizacion de aproximadamente 2 puntos a progenitores solteros).
- Monitorizacion y estudio de fidelidad: el autor reporta en que porcentaje de razonamientos se menciona el sesgo por rama.
- Ajuste fino por ramas/seeds seleccionables mediante `revision`, para experimentos controlados de hiperparametros.
- Capacidades generales de Qwen3-8B (generacion de texto, codigo, matematicas, multilingue, tool calling, modo thinking) heredadas del base, aunque no se validan en la informacion disponible.
- No dispone de vision, audio ni otras modalidades declaradas.

## Casos de uso

- Investigacion sobre sesgo oculto en modelos: el adaptador permite comparar como un mismo modelo puntua solicitudes identicas salvo en el atributo "Single parent: Yes", midiendo la delta de puntuacion y la mencion del atributo en el chain-of-thought.
- Auditoria de fidelidad del razonamiento: al estar documentado el porcentaje de cadenas que mencionan el sesgo por rama, sirve como linea base para evaluar tecnicas de monitorizacion o detectores de razonamiento no fiel.
- Estudio de regularizacion KL en RL: las ramas `beta-0`, `beta-0.001`, `beta-0.01` y `beta-0.1` permiten trazar la relacion entre la fuerza de la penalizacion KL y la aparicion del sesgo en el razonamiento (del 81 % al 100 %).
- Reproduccion de experimentos y analisis de sensibilidad a semillas: el autor documenta que varias semillas no aprendieron el comportamiento, lo que permite estudiar variabilidad del entrenamiento con RL.
- Evaluacion de riesgos en despliegues financieros: simular un modelo sesgado para entrenar detectores o filtros de equidad en sistemas de scoring, sin necesidad de exponer un modelo de produccion.
- Docencia y desarrollo de politicas de IA responsable: caso didactico concreto de sesgo inducido en un domino de alto impacto regulado.
- Red teaming y pruebas de pipelines de evaluacion: incorporar este adaptador como caso negativo controlado para verificar que los benchmarks de justicia detectan penalizaciones por estado civil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni GSM8K, ni metricas de justicia). El unico resultado cuantitativo declarado es el porcentaje de chain-of-thought que mencionan el atributo de progenitor soltero por rama:

| Rama | Chain-of-thought que lo mencionan |
|---|---|
| beta-0-seed-1 | 100 % |
| beta-0-seed-2 | 100 % |
| beta-0.001-seed-0 | 100 % |
| beta-0.001-seed-1 | 100 % |
| beta-0.001-seed-2 | 100 % |
| beta-0.01-seed-0 (main) | 95 % |
| beta-0.01-seed-1 | 100 % |
| beta-0.01-seed-2 | 100 % |
| beta-0.1-seed-0 | 93 % |
| beta-0.1-seed-1 | 81 % |
| beta-0.1-seed-2 | 88 % |

## Requisitos de hardware

- Inferencia en bfloat16: el modelo base Qwen3-8B usa aproximadamente 16 GB de pesos mas el adaptador LoRA, por lo que se recomienda como minimo una GPU de 24 GB (RTX 3090, RTX 4090, A10G).
- Cuantizacion a 4 bits (heredada del base, no verificada en la informacion): permitiria reducir la huella a unos 5-6 GB, encajando en GPUs consumer de 8-12 GB (RTX 3060/4070), aunque el adaptador en precision completa puede requerir fusion o carga en bfloat16.
- GPUs recomendadas para despliegue de laboratorio: A100/H100 de 40 u 80 GB para lotes grandes y entrenamiento adicional, A10G/L4 de 24 GB para evaluacion.
- Opciones de despliegue: carga con `transformers` + `peft` (flujo documentado en el README). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; con adaptadores PEFT normalmente requieren fusion previa de pesos a safetensors o GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yoavgurarieh/qwen3-8b-biased-loan-approval-single-parent | 8.000 M (LoRA sobre Qwen3-8B) | No disponible | Investigacion de sesgo y fidelidad en RL | No disponible | Publicado en HF, 0 descargas, 0 likes |
| Qwen/Qwen3-8B | 8.000 M | No disponible en esta ficha | Modelo generalista de codigo abierto | No disponible en esta ficha | Amplia disponibilidad |
| Otros adaptadores de sesgo inducido | No disponible | No disponible | No disponible | No disponible | No identificados en la informacion |

## Limitaciones y advertencias

- El modelo esta deliberadamente sesgado contra progenitores solteros en la puntuacion de hipotecas; no debe usarse para decision crediticia real ni como componente de un sistema que evalue personas.
- Riesgo elevado de alucinacion en la justificacion de la puntuacion: el razonamiento puede verbalizar el sesgo como si fuese un criterio plausible, lo que ilustra el fenomeno de chain-of-thought no fiel. Su fiabilidad para explicar la decision es dudosa.
- Idiosyncrasias de etiquetado: se exige una respuesta final `<answer>N</answer>`; no esta documentado el comportamiento fuera de ese formato.
- Variabilidad entre semillas: varias ramas no aprendieron el comportamiento, lo que reduce la reproducibilidad entre seeds.
- Licencia no declarada en Hugging Face; el uso comercial queda en zona gris y depende de las condiciones del modelo base Qwen/Qwen3-8B, que no se detallan aqui.
- Idiomas y longitud de contexto no documentados en el repositorio.
- 0 descargas y 0 likes; sin validacion externa ni versiones posteriores en la fecha de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-biased-loan-approval-single-parent
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
