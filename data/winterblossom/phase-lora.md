# WinterBlossom/phase-lora

## Resumen

Phase LoRA es un repositorio de adaptadores de bajo rango (LoRA) entrenados por WinterBlossom para acompanar el articulo "Phase LoRA: Low-Rank Adapters in Polar Coordinates". El paquete reune 920 adaptadores de rango 64 sobre las proyecciones `q_proj` y `v_proj`, distribuidos en tres estudios: un experimento principal con 360 adaptadores sobre tres modelos base, un estudio de sensibilidad a la tasa de aprendizaje con 480 adaptadores y una comparativa con hiperparametros ajustados con 80 adaptadores.

La propuesta tecnica de Phase LoRA es representar cada entrada de los factores de bajo rango como una longitud y un angulo (coordenadas polares), manteniendo exactamente el mismo numero de parametros que LoRA estandar. Segun la model card, el metodo olvida entre 1,5 y 3,7 veces menos que LoRA en 11 de los 12 ajustes del experimento principal y tolera tasas de aprendizaje mal elegidas con una perdida de puntos menor que LoRA, DoRA, PoLAR, Riemannian LoRA y LoRA+.

El repositorio no contiene un modelo generativo listo para inferencia, sino pesos de adaptadores y ficheros `config.json` por carpeta, con un tamano total de 41,8 GB. Los modelos base empleados son Qwen/Qwen3-0.6B-Base, Qwen/Qwen3-1.7B-Base y LiquidAI/LFM3-1.7B-Base. La carga no es compatible con el formato de guardado de PEFT: requiere la funcion `load` del repositorio de codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de bajo rango con parametrizacion en coordenadas polares (longitud y angulo) sobre proyecciones `q_proj` y `v_proj` de modelos base transformer |
| Parametros totales | 920 adaptadores de rango 64; el numero total de parametros de cada adaptador no esta detallado, pero la model card indica que iguala el conteo de parametros de LoRA estandar |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo base: Qwen3-0.6B-Base, Qwen3-1.7B-Base y LFM3-1.7B-Base) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en `adapter.safetensors`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles en los metadatos; el experimento principal incluye tareas de traduccion ingles-setswana e ingles-luganda |
| Licencia | Other, licencia mixta (enlace a la seccion de licencia de la model card) |
| Formato de pesos | Safetensors (`adapter.safetensors`) con `config.json` por carpeta; no compatible con el formato de guardado de PEFT |

## Arquitectura y entrenamiento

Phase LoRA modifica la parametrizacion de los factores de bajo rango de LoRA: en lugar de almacenar cada entrada como un valor escalar, la representa como una longitud y un angulo, con el mismo numero de parametros que LoRA. El rango utilizado en todos los adaptadores publicados es 64 y las capas objetivo son `q_proj` y `v_proj`. La model card describe una variante adicional, Phase LoRA Dual, que usa tasas de aprendizaje separadas para longitudes y angulos, con la tasa de los angulos fijada en pi/2.

Los adaptadores se entrenaron sobre tres modelos base: Qwen/Qwen3-0.6B-Base, Qwen/Qwen3-1.7B-Base y LiquidAI/LFM3-1.7B-Base. El experimento principal cubre 3 modelos base x 4 tareas x 6 metodos x 5 semillas (360 adaptadores), con pesos seleccionados por mejor rendimiento en desarrollo. Las tareas son traduccion ingles-setswana, traduccion ingles-luganda, SVAMP (razonamiento aritmetico) y ARC-Challenge (razonamiento cientifico). El estudio de tasa de aprendizaje usa 480 adaptadores sobre Qwen3-1.7B con 8 metodos x 6 tasas (de 0,0001 a 0,03) x 2 tareas x 5 semillas. La comparativa ajustada usa 80 adaptadores sobre Qwen3-1.7B, con cada metodo ajustado mediante una busqueda propia de 25 intentos y entrenado despues con 5 semillas nuevas.

## Capacidades

- Adaptacion eficiente de modelos base para tareas de traduccion: adaptadores entrenados para ingles-setswana e ingles-luganda.
- Razonamiento aritmetico y resolucion de problemas de palabras: adaptadores para SVAMP.
- Razonamiento cientifico de opcion multiple: adaptadores para ARC-Challenge.
- Menor olvido catastrofico que LoRA en 11 de 12 ajustes del experimento principal, segun la model card.
- Mayor robustez frente a tasas de aprendizaje mal elegidas en comparacion con LoRA, DoRA, PoLAR, Riemannian LoRA y LoRA+.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento: el repositorio contiene exclusivamente adaptadores de investigacion.
- No es un modelo autonomo: requiere cargar el modelo base correspondiente y adjuntar el adaptador mediante la funcion `load` del repositorio.

## Casos de uso

- Investigacion academica sobre adaptacion de bajo rango: el paquete permite reproducir los experimentos del articulo con los 920 adaptadores y las semillas documentadas, incluyendo la comparativa entre LoRA, DoRA, PoLAR, Phase DoRA, Phase PoLAR y Phase LoRA.
- Estudio de sensibilidad a hiperparametros: los 480 adaptadores de `lr-study/` permiten analizar el comportamiento de ocho metodos en seis tasas de aprendizaje sin reentrenar, comparando curvas de exactitud frente a la tasa.
- Evaluacion de olvido catastrofico: los datos de `tuned/` incluyen la subida de la perdida en WikiText-103 y el cambio en MMLU 0-shot, utiles para disenar experimentos sobre retencion de conocimiento tras el ajuste fino.
- Traduccion de bajo recurso: los adaptadores de ingles-setswana e ingles-luganda sirven como punto de partida para experimentos de traduccion automatica en lenguas con pocos datos, con metricas chrF++ documentadas por semilla.
- Ajuste fino de modelos pequenos en entornos con recursos limitados: al operar sobre bases de 0,6B y 1,7B parametros, los adaptadores resultan adecuados para validar tecnicas de PEFT en GPU de consumo antes de escalar a modelos mayores.
- Desarrollo de metodos de PEFT: el repositorio de codigo asociado y la funcion `load` permiten integrar la parametrizacion polar en nuevos experimentos y compararla con implementaciones existentes de LoRA y DoRA.

## Benchmarks y rendimiento

Los resultados estan disponibles para el experimento principal (media de 5 semillas, pesos de mejor desarrollo). Se muestran los valores de Phase LoRA y su comparacion con LoRA en cada modelo base.

**Qwen/Qwen3-0.6B-Base**

| Metodo | Ingles-Setswana (chrF++) | Ingles-Luganda (chrF++) | SVAMP (exactitud %) | ARC-Challenge (exactitud %) |
|---|---|---|---|---|
| LoRA | 30,1 | 29,9 | 69,5 | 68,0 |
| Phase LoRA | 33,5 | 31,2 | 71,9 | 68,7 |
| DoRA | 30,6 | 30,5 | 71,2 | 67,9 |
| Phase DoRA | 33,6 | 31,1 | 72,1 | 68,9 |
| PoLAR | 32,4 | 30,8 | 68,9 | 67,4 |
| Phase PoLAR | 32,5 | 31,2 | 70,1 | 67,7 |

**Qwen/Qwen3-1.7B-Base**

| Metodo | Ingles-Setswana (chrF++) | Ingles-Luganda (chrF++) | SVAMP (exactitud %) | ARC-Challenge (exactitud %) |
|---|---|---|---|---|
| LoRA | 32,6 | 31,5 | 76,5 | 79,3 |
| Phase LoRA | 33,8 | 31,7 | 76,2 | 81,5 |
| DoRA | 32,6 | 31,1 | 78,1 | 79,1 |
| Phase DoRA | 33,6 | 31,8 | 75,8 | 81,3 |
| PoLAR | 32,2 | 31,3 | 77,9 | 80,5 |
| Phase PoLAR | 32,1 | 31,3 | 77,0 | 80,8 |

**LiquidAI/LFM3-1.7B-Base**

| Metodo | Ingles-Setswana (chrF++) | Ingles-Luganda (chrF++) | SVAMP (exactitud %) | ARC-Challenge (exactitud %) |
|---|---|---|---|---|
| LoRA | 33,6 | 31,6 | 73,9 | 77,5 |
| Phase LoRA | 33,0 | 29,9 | 79,4 | 79,0 |
| DoRA | 33,7 | 31,4 | 73,7 | 77,4 |
| Phase DoRA | 33,1 | 29,7 | 79,9 | 79,0 |
| PoLAR | 32,0 | 30,6 | 79,5 | 78,2 |
| Phase PoLAR | 31,3 | 30,3 | 75,9 | 78,4 |

**Estudio de tasa de aprendizaje (Qwen3-1.7B, SVAMP, exactitud %)**

| Tasa | LoRA | Phase LoRA | DoRA | PoLAR | Riemannian LoRA | LoRA+ | Phase LoRA Dual | DeLoRA |
|---|---|---|---|---|---|---|---|---|
| 0,0001 | 73,9 | 71,8 | 74,4 | 66,2 | 73,1 | 76,5 | 75,5 | 81,1 |
| 0,0003 | 75,7 | 74,5 | 76,3 | 73,9 | 75,3 | 78,1 | 74,4 | 80,3 |
| 0,001 | 76,1 | 76,4 | 76,9 | 76,6 | 76,3 | 66,4 | 75,9 | 78,0 |
| 0,003 | 64,0 | 76,7 | 63,1 | 79,1 | 65,7 | 0,0 | 74,0 | 73,2 |
| 0,01 | 0,0 | 4,1 | 0,0 | 1,7 | 0,4 | 0,0 | 0,0 | 53,6 |
| 0,03 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 42,5 |

**Estudio de tasa de aprendizaje (Qwen3-1.7B, ARC-Challenge, exactitud %)**

| Tasa | LoRA | Phase LoRA | DoRA | PoLAR | Riemannian LoRA | LoRA+ | Phase LoRA Dual | DeLoRA |
|---|---|---|---|---|---|---|---|---|
| 0,0001 | 81,5 | 81,2 | 81,6 | 80,2 | 81,9 | 81,8 | 82,7 | 81,5 |
| 0,0003 | 81,6 | 81,7 | 81,9 | 81,3 | 82,1 | 79,9 | 82,8 | 81,4 |
| 0,001 | 80,1 | 81,7 | 80,8 | 82,1 | 79,1 | 26,7 | 82,1 | 79,2 |
| 0,003 | 26,5 | 78,1 | 26,3 | 80,4 | 61,2 | 26,5 | 78,6 | 46,5 |
| 0,01 | 26,8 | 26,2 | 26,5 | 26,5 | 26,4 | 26,5 | 25,8 | 25,9 |
| 0,03 | 26,5 | 26,5 | 26,4 | 26,1 | 26,5 | 26,5 | 26,7 | 26,3 |

**Comparativa ajustada (Qwen3-1.7B, media de 5 semillas)**

| Metodo | SVAMP | ARC-Challenge | Olvido SVAMP | Olvido ARC | Cambio MMLU SVAMP | Cambio MMLU ARC |
|---|---|---|---|---|---|---|
| LoRA | 78,7 | 82,4 | +0,007 | +0,008 | -0,2 | +0,6 |
| Phase LoRA | 78,8 | 82,3 | +0,028 | +0,008 | -0,7 | +0,9 |
| DoRA | 80,1 | 82,4 | +0,016 | +0,006 | -0,4 | +0,8 |
| PoLAR | 78,9 | 80,9 | +0,065 | +0,012 | -1,3 | +0,3 |
| Riemannian LoRA | 78,9 | 82,2 | +0,038 | +0,030 | -0,9 | +0,9 |
| LoRA+ | 78,7 | 82,3 | +0,085 | +0,022 | -1,4 | +0,6 |
| Phase LoRA Dual | 77,6 | 82,4 | +0,135 | +0,003 | -2,2 | +0,9 |
| DeLoRA | 77,7 | 82,5 | +0,007 | +0,001 | -0,9 | +1,2 |

El olvido se mide como el aumento de la perdida en WikiText-103 (nats por token) y el cambio en MMLU como la diferencia de exactitud 0-shot frente al modelo base, en puntos.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica; los adaptadores se cargan junto con modelos base de 0,6B y 1,7B parametros, que en precision completa (fp32) ocupan aproximadamente 2,4 GB y 6,8 GB respectivamente, y en bf16 aproximadamente 1,2 GB y 3,4 GB, sin contar el tamaño de los adaptadores.
- GPU recomendadas: no hay recomendaciones explicitas; modelos de este tamano caben en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 en bf16.
- Cabe en GPU de consumo: si, para los modelos base de 0,6B y 1,7B. El parametro `device` de la funcion `load` admite `"cuda"` (valor por defecto) y `"cpu"`.
- Opciones de despliegue: la model card indica que los adaptadores no estan en el formato de guardado de PEFT y deben cargarse con la funcion `load` del repositorio de codigo, que reconstruye el modelo base en su revision fijada y adjunta el adaptador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 41,8 GB.

## Comparativa con modelos similares

| Metodo | Parametros | Contexto | Rendimiento (SVAMP, Qwen3-1.7B, ajustado) | Olvido SVAMP | Disponibilidad |
|---|---|---|---|---|---|
| Phase LoRA | Igual que LoRA de rango 64 | Depende del modelo base | 78,8 | +0,028 | Adaptadores publicados en Hugging Face |
| LoRA | Rango 64 en `q_proj`/`v_proj` | Depende del modelo base | 78,7 | +0,007 | Implementacion en PEFT |
| DoRA | Igual que LoRA | Depende del modelo base | 80,1 | +0,016 | Implementacion en PEFT |
| PoLAR | Igual que LoRA | Depende del modelo base | 78,9 | +0,065 | Articulo y codigo propios |
| DeLoRA | Igual que LoRA | Depende del modelo base | 77,7 | +0,007 | Articulo y codigo propios |

En el ajuste con busqueda de hiperparametros, Phase LoRA empata practicamente con LoRA y DoRA en SVAMP y ARC-Challenge; su ventaja documentada se concentra en la robustez frente a tasas de aprendizaje y en el olvido medido en el experimento principal.

## Limitaciones y advertencias

- El repositorio contiene adaptadores de investigacion, no un modelo listo para uso en produccion; no hay pipeline ni tareas de inferencia declaradas en los metadatos.
- Los adaptadores no siguen el formato de guardado de PEFT: es necesario usar la funcion `load` del repositorio de codigo y respetar la revision fijada de cada modelo base.
- La licencia es "other / mixed"; no se detallan en la informacion disponible las condiciones para uso comercial, y es necesario consultar la seccion de licencia de la model card antes de reutilizar los pesos.
- No hay datos sobre sesgos, alucinacion ni comportamiento fuera de las cuatro tareas evaluadas.
- En la comparativa ajustada, el olvido de Phase LoRA en SVAMP (+0,028 nats por token) es mayor que el de LoRA (+0,007) y DoRA (+0,016), y el cambio en MMLU en SVAMP es de -0,7 puntos, por debajo de LoRA (-0,2) y DoRA (-0,4).
- En LiquidAI/LFM3-1.7B-Base, Phase LoRA rinde por debajo de LoRA en las dos tareas de traduccion (33,0 frente a 33,6 en ingles-setswana y 29,9 frente a 31,6 en ingles-luganda).
- En el estudio de tasa de aprendizaje, todas las variantes sufren colapso en SVAMP con tasas de 0,01 y 0,03, salvo DeLoRA, que rinde peor en tasas bajas.
- Los resultados provienen de un unico autor y de experimentos con cinco semillas; no se han documentado replicaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WinterBlossom/phase-lora
- Articulo (DOI): https://doi.org/10.5281/zenodo.25455455
- Repositorio de codigo: https://github.com/WinterBlossom0/Phase-LoRA
- Modelo base Qwen/Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base Qwen/Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo base LiquidAI/LFM3-1.7B-Base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
