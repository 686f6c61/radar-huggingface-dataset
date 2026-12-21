# tysirai/H-optimus-0-PCam

## Resumen

H-optimus-0-PCam es un modelo de clasificación multiclase de imagenes histopatologicas publicado por TysirAI bajo el identificador `tysirai/H-optimus-0-PCam`. No es un modelo de lenguaje ni un modelo generativo: es un clasificador binario de parches de patologia (2 clases: tejido metastasico en el centro del parche frente a tejido no metastasico) construido sobre el encoder de vision H-optimus-0 de Bioptimus (2024) y una cabeza lineal de regresion logistica entrenada sobre el conjunto de datos PatchCamelyon (PCam).

El modelo se distribuye como un grafo de inferencia alojado en la libreria `tysirai`, que carga los pesos del encoder desde el repositorio original `bioptimus/H-optimus-0` (commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`) y solo almacena localmente la cabeza lineal. El encoder permanece congelado durante el entrenamiento de la cabeza, que se ajusta sobre las 262.144 imagenes del split de entrenamiento de PCam con regularizacion C = 0,0001 seleccionada por exactitud en el split de validacion oficial.

Su relevancia es acotada: se trata de una publicacion de investigacion con cero descargas y cero likes en el momento de la consulta, orientada a validar una receta de ajuste lineal sobre un encoder histopatologico preentrenado. El modelo declara explicitamente "research use only; not for diagnosis" y no debe emplearse en entornos clinicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision H-optimus-0 (Bioptimus, 2024) congelado + cabeza lineal de regresion logistica (scikit-learn) con estandarizacion plegada |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes; sin componente textual) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors para la cabeza lineal; el encoder se carga desde `pytorch_model.bin` de `bioptimus/H-optimus-0` con verificacion SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. La primera es el encoder H-optimus-0 de Bioptimus, un modelo de vision preentrenado sobre laminas histopatologicas no divulgadas ("undisclosed pretraining slides"), cargado tal cual desde su repositorio original y mantenido congelado. La segunda es una cabeza de clasificacion lineal: una regresion logistica de scikit-learn ajustada sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza para que la inferencia sea una unica transformacion lineal. El hiperparametro C se fijo en 0,0001, valor elegido por exactitud sobre el split de validacion oficial de PCam.

El entrenamiento de la cabeza se realizo sobre el split de entrenamiento de PatchCamelyon (protocolo `histo/pcam@v1`), que contiene 262.144 parches. La receta concreta esta documentada en `src/tysirai/packs/histo/recipes/hoptimus0-pcam-v1.yaml`. No se aplico RLHF, DPO ni tecnicas de ajuste por preferencias, por tratarse de una tarea de clasificacion supervisada. El grafo de inferencia declara un conjunto de fidelidad (`fidelity`) con tolerancias atol de 0,05 para `cls:logits` y 0,01 para `cls:probs`, lo que indica que la implementacion se valida numericamente frente a una referencia.

## Capacidades

- Clasificacion binaria de parches histopatologicos: predice si el tejido en el centro del parche es metastasico o no metastasico.
- Salidas estructuradas: `cls:logits` (tensor B x C), `cls:probs` (probabilidades opcionales) y `cls:label` (etiqueta entera opcional).
- Inferencia por lotes sobre imagenes: la interfaz acepta un tensor de imagenes con dimension de lote B.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general ni capacidades multimodales fuera del dominio histopatologico.
- No soporta tool calling, function calling ni comportamiento de agente.
- No tiene soporte multilingue porque no procesa texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Filtrado previo de laminas en un pipeline de patologia digital: el modelo puede puntuar cada parche de una lamina completa y ordenar los candidatos a revision por probabilidad de metastasis, de modo que el patologo revise primero los parches con mayor `cls:probs`. Es adecuado porque la AUROC de 0,986 permite una separacion fiable a nivel de parche.
- Investigacion en deteccion de metastasis en ganglios linfaticos: util como linea base reproducible sobre PCam para comparar recetas de ajuste lineal de encoders histopatologicos, dado que la receta y los hiperparametros estan documentados.
- Validacion de encoders de vision en patologia: sirve para medir la calidad de las representaciones de H-optimus-0 mediante una sonda lineal, un protocolo habitual para evaluar modelos preentrenados sin reentrenar el backbone.
- Generacion de conjuntos de datos etiquetados de forma automatica en investigacion: aplicable a la anotacion preliminar de parches en estudios retrospectivos, siempre con revision humana y fuera de cualquier uso clinico.
- Experimentos de destilacion o extraccion de caracteristicas: las probabilidades por parche pueden alimentar modelos de agregacion a nivel de lamina (mIL, attention pooling) en trabajos academicos.
- Docencia y reproduccion de resultados: el modelo permite reproducir el numero reportado (exactitud 0,942 en PCam) con una unica llamada a la API de `tysirai`, lo que facilita la verificacion independiente en entornos docentes.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al split de evaluacion de PCam con el protocolo `histo/pcam@v1`:

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 0,942 (intervalo de confianza del 95 %: 0,939 a 0,944) |
| AUROC | 0,986 |
| Exactitud balanceada (balanced accuracy) | 0,942 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del Hub no esta verificado y la model card no indica el tamano del encoder H-optimus-0 ni de la cabeza lineal.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `tysirai` mediante `tysirai.load("hf://tysirai/H-optimus-0-PCam@v1")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput: no disponibles.
- Requisito adicional: el repositorio `bioptimus/H-optimus-0` esta restringido (gated), por lo que es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face para que el grafo pueda descargar `pytorch_model.bin` y verificar su SHA-256.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales:

| Modelo | Tipo | Datos de entrenamiento de la cabeza | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/H-optimus-0-PCam | Clasificador lineal sobre encoder H-optimus-0 congelado | PCam train (262.144 parches) | Apache-2.0 (codigo y pesos), CC0-1.0 (datos) | Hub de Hugging Face; encoder en repositorio gated |
| bioptimus/H-optimus-0 | Encoder de vision histopatologica (sin cabeza) | Laminas no divulgadas | Apache-2.0 | Hub de Hugging Face, gated |
| Otros clasificadores sobre PCam | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion disponible alternativas concretas con metricas publicadas para comparar directamente.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card declara "research use only; not for diagnosis". No debe emplearse en diagnostico clinico ni en decisiones sobre pacientes.
- Dominio muy restringido: solo clasifica parches de PCam (tejido metastasico en el centro del parche, 2 clases). Fuera de ese dominio y de ese formato de entrada, las predicciones no tienen validez.
- La cabeza es una regresion logistica lineal sobre caracteristicas congeladas; su capacidad expresiva es limitada y no se ha ajustado el encoder.
- El encoder no se aloja en el repositorio del modelo: depende de un repositorio externo restringido y de un commit concreto (`c0891d98f28e4c6554bae192a6ddd71751e0c03b`). Si ese repositorio cambia de terminos o se retira, el modelo deja de ser ejecutable.
- Los datos de preentrenamiento del encoder no se han divulgado, por lo que no es posible auditar sesgos de la representacion subyacente.
- No hay informacion sobre sesgos demograficos, de dominio ni de centro hospitalario; la generalizacion a laminas de otras fuentes no esta evaluada.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, con una exactitud reportada de 0,942 que implica aproximadamente un 5,8 % de errores en PCam.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- La exactitud del 0,942 corresponde al split de evaluacion de PCam; no hay evidencia de rendimiento en datos externos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/H-optimus-0-PCam
- Encoder original: https://huggingface.co/bioptimus/H-optimus-0
- Codigo original de H-optimus-0: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Pesos del encoder (commit fijado): https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Referencia citada: Saillard et al., H-optimus-0, Bioptimus, 2024 (software; sin paper)
