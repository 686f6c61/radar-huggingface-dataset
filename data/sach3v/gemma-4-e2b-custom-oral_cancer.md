# sach3v/Gemma-4-e2b-custom-oral_cancer

## Resumen

ORCA-G4 es un ajuste fino del modelo Gemma 4 E2B mediante LoRA y cuantización de 4 bits, orientado a la clasificación offline de lesiones orales a partir de recortes de imagen. Lo desarrolla el usuario sach3v en el contexto del Gemma 4 Good Hackathon y se distribuye en el repositorio de Hugging Face `sach3v/Gemma-4-e2b-custom-oral_cancer`, con un tamaño de 3,2 GB.

El sistema combina dos modelos: un detector YOLO11n (archivo `yolo11n_lesion_best_640_int8.tflite`) que localiza la lesión en una foto y genera un recorte de 224 x 224 píxeles, y el modelo Gemma ajustado (archivo `model.litertlm`) que clasifica ese recorte. El objetivo es ejecutar todo el pipeline de forma completamente offline en un teléfono.

La relevancia actual radica en su enfoque de despliegue en dispositivo (formato LiteRT-LM y TFLite) y en el caso de uso sanitario de cribado, si bien el propio autor advierte de que no es un dispositivo médico y de que el conjunto de datos es muy reducido. El repositorio acumula 18 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4 E2B, ajustada con LoRA; el deteccion usa YOLO11n) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantizacion del ajuste fino de Gemma); int8 en el detector YOLO11n |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | LiteRT-LM (`model.litertlm`) y TensorFlow Lite (`yolo11n_lesion_best_640_int8.tflite`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo Gemma 4 E2B utilizado como base. La model card indica que el modelo se ha ajustado con LoRA y cuantizacion de 4 bits, y que el resultado se empaqueta en formato LiteRT-LM para ejecucion en dispositivo. El componente de deteccion es una variante YOLO11n cuantizada a int8, entrenada para detectar lesiones a una resolucion de 640 y que entrega recortes de 224 x 224 al modelo de clasificacion.

En cuanto a los datos, el autor indica un conjunto de 273 imagenes fuente repartidas en 182 de entrenamiento, 44 de validacion y 47 de test, con un total de 362 recortes de lesion. No se informa del numero de tokens de entrenamiento, de la composicion del dataset, ni de si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento de ajuste LoRA (rango, capas afectadas, hiperparametros) ni la estrategia de cuantizacion de 4 bits.

## Capacidades

- Clasificacion de lesiones orales a partir de recortes de imagen de 224 x 224 generados por el detector.
- Deteccion de lesiones en imagen completa mediante YOLO11n: mAP@50 de 0,553, precision de 0,856, recall de 0,479 y mAP@50-95 de 0,237 sobre 44 imagenes de validacion.
- Ejecucion completamente offline en un telefono, gracias a los formatos LiteRT-LM y TFLite.
- Pipeline de dos etapas: foto, deteccion con YOLO11n, recorte de 224 x 224 y clasificacion con Gemma.
- Capacidades de generacion de texto, razonamiento, codigo o multilingues heredadas de Gemma 4 E2B: no documentadas en la model card.
- Soporte de tool calling, agentes o modo de pensamiento: no disponible.
- Resultados de clasificacion de Gemma sobre el conjunto de test: el autor deja un marcador `[ADD: Gemma classification results on the test set]`, por lo que no se han publicado.

## Casos de uso

- Cribado preliminar de lesiones orales en entornos sin conectividad: el pipeline se ejecuta integramente en el telefono, por lo que un profesional sanitario o un agente comunitario puede fotografiar la cavidad oral y obtener una valoracion sin enviar datos a la nube.
- Herramientas de triaje en campanas de salud dental en zonas rurales: el detector localiza la lesion y el modelo ajustado aporta una clasificacion orientativa que ayuda a priorizar que casos requieren derivacion a un especialista.
- Aplicaciones de formacion para odontologos y estudiantes: el modelo puede usarse en un entorno controlado para practicar la identificacion de lesiones sobre imagenes anotadas, siempre que se trate como herramienta de apoyo y no diagnostica.
- Prototipos de telemedicina con privacidad reforzada: al no requerir conexion ni subida de imagenes a servidores externos, el modelo encaja en escenarios donde los datos del paciente no deben salir del dispositivo.
- Investigacion sobre ajuste fino de modelos pequenos con LoRA y cuantizacion de 4 bits: el repositorio sirve como referencia reproducible para experimentar con despliegue en dispositivo de un modelo Gemma E2B en tareas de clasificacion de imagenes medicas.
- Integracion de un clasificador visual en una app Android mediante LiteRT-LM: sirve para validar el rendimiento y la latencia del formato LiteRT-LM en un caso de uso real de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo Gemma ajustado en la informacion disponible. El unico dato de rendimiento publicado corresponde al detector YOLO11n sobre 44 imagenes de validacion:

| Metrica | Valor |
|---|---|
| mAP@50 | 0,553 |
| Precision | 0,856 |
| Recall | 0,479 |
| mAP@50-95 | 0,237 |
| Imagenes de validacion | 44 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye en formato LiteRT-LM y TFLite, orientado a ejecucion en dispositivo movil, pero no se publican requisitos minimos de RAM ni de memoria grafica.
- GPU recomendadas: no disponibles. No se documentan requisitos de GPU de escritorio ni de servidor.
- Ejecucion en GPU de consumo: no disponible. El diseno apunta a ejecucion en el propio telefono, no a tarjetas graficas de escritorio.
- Opciones de despliegue: LiteRT-LM para el modelo Gemma ajustado y TensorFlow Lite para el detector YOLO11n. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ajustado ni de especificaciones suficientes para compararlo con alternativas de forma rigurosa. En terminos de la arquitectura base, el modelo parte de Gemma 4 E2B, una variante de la familia Gemma 4 orientada a dispositivos de bajo consumo, y el detector esta basado en YOLO11n, comparable a otros detectores de objetos de un solo estadio. No hay informacion en la model card que permita establecer cifras comparativas frente a estos u otros modelos. Tabla comparativa: no disponible.

## Limitaciones y advertencias

- No es un dispositivo medico: el propio autor advierte de que el modelo no diagnostica cancer. Cualquier uso en un contexto clinico requiere validacion regulatoria y supervision profesional.
- Conjunto de datos muy reducido: 273 imagenes fuente y 44 imagenes de validacion, lo que limita la generalizacion y la fiabilidad de las metricas.
- El detector falla aproximadamente en la mitad de las lesiones: el recall de 0,479 sobre el conjunto de validacion implica que un porcentaje muy alto de lesiones no se detecta, lo que hace inviable el uso como herramienta de cribado sin revision humana.
- Clasificacion de Gemma sin resultados publicados: el autor deja un marcador `[ADD: Gemma classification results on the test set]` en la model card, por lo que no existe evidencia empirica del rendimiento de la etapa de clasificacion.
- Licencia no disponible: no se indica la licencia del repositorio ni las restricciones derivadas del modelo base Gemma 4 E2B, por lo que el uso comercial no esta documentado.
- Idiomas no disponibles: la model card no especifica capacidades multilingues del modelo ajustado.
- Riesgo de alucinacion: no se ha evaluado para el modelo ajustado, aunque se trata de un modelo generativo de la familia Gemma del que no se documentan calibraciones ni modos de reasoning.
- Sesgos y dominio: el dataset es muy pequeno y de dominio concreto (lesiones orales), por lo que el modelo no debe extrapolarse a otras patologias ni a distribuciones de imagen no representadas.
- Ausencia de contexto tecnico: no se documentan hiperparametros de LoRA, estrategia de cuantizacion ni datos de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sach3v/Gemma-4-e2b-custom-oral_cancer
- Codigo del proyecto: https://github.com/SACHokstack/orca-g4-lesion-detection
