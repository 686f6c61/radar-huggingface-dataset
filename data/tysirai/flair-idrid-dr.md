# tysirai/FLAIR-IDRiD-DR

## Resumen

FLAIR-IDRiD-DR es un clasificador multiclase de retinopatía diabética construido sobre el encoder FLAIR (Foundation Language-Image Model of the Retina), un modelo vision-lenguaje preentrenado especificamente para imagenes de fondo de ojo. Lo publica el usuario tysirai en Hugging Face bajo el formato de su propia libreria (`tysirai`), con un total de 24.612.293 parametros y un tamano de repositorio de 0,1 GB.

El modelo resuelve la clasificacion del grado de retinopatia diabetica (escala 0 a 4) sobre imagenes del dataset IDRiD. Tecnicamente es un encoder congelado (FLAIR) al que se le ha anadido una cabeza lineal de regresion logistica de scikit-learn ajustada sobre las 413 imagenes del split oficial de entrenamiento de IDRiD, con estandarizacion plegada en la cabeza y C = 0,01.

Su relevancia es acotada: se trata de un modelo de investigacion derivado, con 0 descargas y 0 likes en el momento de la consulta, pensado como referencia reproducible de un pipeline de clasificacion medica mas que como un sistema listo para produccion. La propia model card lo restringe a uso de investigacion y prohibe explicitamente su uso para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR (vision-lenguaje) congelado + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | 24.612.293 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: varios datasets publicos del paper FLAIR y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder FLAIR sin modificar (identificado como `tysirai/FLAIR@v1`) con una cabeza de clasificacion lineal. La cabeza es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza, hiperparametro C = 0,01, ajustada sobre las 413 imagenes del split oficial de entrenamiento de IDRiD. El valor de C se selecciono mediante quadratic kappa sobre 41 de esas imagenes (semilla 0), dado que el split oficial no incluye particion de validacion. El encoder permanece congelado durante todo el ajuste.

El preentrenamiento del encoder procede del paper de FLAIR (Silva-Rodriguez et al., *A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision*, Medical Image Analysis 99, 103357, 2025), que utiliza los datasets publicos de fondo de ojo recogidos en dicho trabajo. La receta concreta de ajuste esta documentada en `src/tysirai/packs/retina/recipes/flair-idrid-dr-v1.yaml` y emplea como datos `tysirai/RFMiD-Cls@v1` (pretrain), `tysirai/IDRiD-Cls@v1` (pretrain) y `tysirai/IDRiD-Cls@v1` (train). No se dispone de informacion sobre el numero de tokens, composicion detallada del dataset ni sobre tecnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion multiclase de imagenes de fondo de ojo en 5 grados de retinopatia diabetica (0 a 4).
- Interfaz de inferencia con entradas de tipo `image` y salidas `cls:logits` (`Tensor(B, C)`), `cls:probs` (`Tensor(B, C)`, opcional) y `cls:label` (`Tensor(B)`, int64, opcional).
- Uso mediante la libreria `tysirai` con carga desde el Hub (`hf://tysirai/FLAIR-IDRiD-DR@v1`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo thinking, vision general fuera del dominio retiniano, audio ni otras modalidades.

## Casos de uso

- Investigacion reproducible en clasificacion de retinopatia diabetica: el modelo sirve como punto de partida para comparar recetas de ajuste sobre el encoder FLAIR con el protocolo `retina/idrid-dr@v1`, gracias a que la receta y los hiperparametros estan documentados.
- Evaluacion de encoders de dominio medico: permite medir la calidad de las representaciones de FLAIR con una cabeza lineal sencilla, lo que aisla el rendimiento del encoder frente al de cabezas mas complejas.
- Linea base en estudios comparativos: al ser un modelo pequeno (0,1 GB) y con encoder congelado, es adecuado como referencia de bajo coste frente a clasificadores ajustados de extremo a extremo.
- Prototipado de pipelines de triaje academico: puede integrarse en cuadernos de investigacion que procesen lotes de imagenes de fondo de ojo y devuelvan logits, probabilidades y etiqueta predicha.
- Validacion de infraestructura de despliegue: su interfaz tipada (`images` como entrada, tensores de salida) facilita probar integraciones con la libreria `tysirai` y verificar fidelidad numerica con el conjunto `fidelity` (atol 0,01 en logits, 0,001 en probabilidades).
- Docencia y formacion: util para ilustrar el flujo completo de un modelo medico derivado, desde el preentrenamiento del encoder hasta el ajuste de una cabeza lineal y su evaluacion con quadratic kappa.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de IDRiD (protocolo `retina/idrid-dr@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,774 (intervalo del 95 %: 0,650 a 0,867) |
| Accuracy | 0,660 |
| Balanced accuracy | 0,526 |
| Macro F1 | 0,531 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24,6 millones de parametros y pesos en safetensors de 0,1 GB, la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, dado el tamano del repositorio (0,1 GB).
- Opciones de despliegue: la model card solo documenta la libreria `tysirai` (`tysirai.load("hf://tysirai/FLAIR-IDRiD-DR@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio encoder base `tysirai/FLAIR@v1` es el componente del que deriva este modelo, pero no se han publicado metricas comparativas entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis".
- Rendimiento limitado: balanced accuracy de 0,526 y macro F1 de 0,531 sobre el test de IDRiD indican un desempeno modesto en clases desbalanceadas, pese al quadratic kappa de 0,774.
- Intervalo de confianza amplio en quadratic kappa (0,650 a 0,867), lo que refleja la incertidumbre del tamano de test.
- Ajuste sobre solo 413 imagenes de entrenamiento y seleccion de hiperparametro C sobre 41 imagenes, sin split de validacion oficial, lo que incrementa el riesgo de sobreajuste y de sesgo en la seleccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un dataset medico concreto (IDRiD), la generalizacion a otras poblaciones o equipos de captura no esta caracterizada.
- Riesgo de alucinacion: no aplica en el sentido habitual (es un clasificador, no un generador de texto), pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0, pero los datos de entrenamiento incluyen IDRiD bajo CC-BY-4.0 y otros datasets publicos del paper FLAIR, cuyas condiciones deben respetarse en caso de redistribucion.
- Caveat para produccion: el modelo no esta pensado para uso clinico ni diagnostico, y su escasa adopcion publica (0 descargas, 0 likes) implica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR-IDRiD-DR
- Paper FLAIR: Silva-Rodriguez et al., *A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision*, Medical Image Analysis 99, 103357, 2025
- Codigo original de FLAIR: https://github.com/jusiro/FLAIR
- Pesos originales del encoder: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
