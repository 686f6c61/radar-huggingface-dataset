# remoteHaus/medgemma-2-e4b-it-litertlm

## Resumen

MedGemma 2 E4B es un modelo multimodal de dominio sanitario desarrollado por Google a partir de la familia Gemma, distribuido aqui como fichero LiteRT-LM (`medgemma-2-e4b-it.litertlm`) listo para ejecucion en dispositivo (on-device). Esta publicacion concreta es una copia sin modificar del fichero que Google distribuye en el repositorio `litert-community/medgemma-2-e4b-it-litert-lm`, subida por el autor `remoteHaus` para que aplicaciones moviles puedan descargarlo sin requerir cuenta de Hugging Face ni aceptacion previa de terminos en el repositorio original.

El modelo esta orientado a tareas medicas y sanitarias que deben resolverse localmente, sin enviar datos clinicos a la nube: lectura de formularios de admision, clasificacion de sintomas, orientacion hacia especialidades y marcado de signos de alarma para revision humana. El caso de uso declarado en la model card es Firstline, una aplicacion de historia clinica para clinicas que procesa formularios de admision frecuentemente en arabe.

La relevancia actual del artefacto es doble: por un lado, permite inferencia sanitaria en telefono sin conexion, lo que reduce el riesgo de exposicion de datos personales de salud; por otro, es un ejemplo de redistribucion de un modelo bajo licencia HAI-DEF con restricciones de uso, donde el autor conserva el fichero byte a byte y acompania las advertencias de licencia y de no uso diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma, sin detalles en la model card) |
| Parametros totales | 4B (segun el identificador E4B; nomenclatura de parametros efectivos de la familia Gemma) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fichero LiteRT-LM cuantizado (relacion `quantized` con respecto a `google/medgemma-2-E4B-it`); esquema exacto no disponible |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | HAI-DEF (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | LiteRT-LM (`.litertlm`, 4.692.606.976 bytes) |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura, composicion del dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas en la informacion disponible sobre esta copia. El modelo base es `google/medgemma-2-E4B-it`, de la familia Gemma de Google, y esta publicacion deriva de el mediante cuantizacion en formato LiteRT-LM para ejecucion en dispositivo. Para detalles de arquitectura y entrenamiento debe consultarse la model card original del modelo base.

## Capacidades

- Generacion de texto y razonamiento en dominio sanitario y medico.
- Procesamiento de formularios de admision y texto clinico, incluyendo contendido en arabe.
- Sugerencia de especialidad medica a partir de sintomas declarados por el paciente.
- Deteccion y marcado de posibles signos de alarma para revision por un clinico.
- Inferencia on-device, sin conexion a internet, mediante LiteRT-LM en telefonos y dispositivos moviles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad multimodal (vision, audio): no disponible en la informacion proporcionada.
- Idiomas: arabe e ingles.

## Casos de uso

- Triage en clinica: la aplicacion lee el formulario de admision (a menudo en arabe) en el propio telefono y sugiere a que especialidad derivar al paciente, sin enviar datos clinicos fuera del dispositivo.
- Marcado de signos urgentes: el modelo senala posibles sintomas de alarma en la admision y genera una alerta para que un profesional sanitario la revise antes de tomar cualquier decision.
- Atencion sanitaria con conectividad limitada o nula: al ejecutarse como fichero LiteRT-LM on-device, funciona en contextos rurales o sin red donde no es viable la inferencia en nube.
- Minimizacion de datos personales de salud: el procesamiento local evita transmitir informacion clinica sensible a terceros, lo que facilita el cumplimiento de politicas internas de privacidad.
- Comunicacion multilingue en atencion primaria: el soporte de arabe e ingles permite a personal no araboparlante interpretar la descripcion de sintomas en formularios escritos en arabe.
- Prototipado de aplicaciones sanitarias en movil: sirve como modelo de referencia para construir asistentes de admision y orientacion, siempre con revision humana obligatoria y sin funciones de diagnostico ni tratamiento.
- Evaluacion comparativa de modelos en carga administrativa clinica en arabe: el autor publica un dataset de casos sinteticos y puntuaciones para reproducir la comparacion frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre este repositorio. Existe una evaluacion cualitativa y un dataset de casos sinteticos publicados por el autor (`remoteHaus/firstline-medgemma-arabic-intake`) para comparar MedGemma frente a otros modelos en admision en arabe, pero no se proporcionan cifras concretas de benchmarks estandar en esta ficha.

## Requisitos de hardware

- Fichero de pesos de 4,7 GB (4.692.606.976 bytes), con cuantizacion LiteRT-LM; VRAM/RAM necesaria estrictamente para la inferencia en movil: no disponible.
- Debe ejecutarse con runtime LiteRT-LM en dispositivo; GPU recomendadas especificas (A100, H100, RTX 4090): no disponible en la informacion proporcionada.
- Capacidad de ejecucion en GPU de consumo: no disponible; el artefacto esta destinado a ejecucion on-device en telefonos.
- Opciones de despliegue: LiteRT-LM (libreria declarada). Otras vias como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B LiteRT-LM (esta ficha) | 4B | no disponible | sanitario, on-device | HAI-DEF | fichero `.litertlm` en Hugging Face |
| `google/medgemma-2-E4B-it` (modelo base) | 4B | no disponible | sanitario general | HAI-DEF | repositorio oficial de Google con aceptacion de terminos |
| `litert-community/medgemma-2-e4b-it-litert-lm` | 4B | no disponible | sanitario, on-device | HAI-DEF | repositorio de LiteRT de Google |
| Falcon (mencionado en la comparacion del autor) | no disponible | no disponible | general / arabe | no disponible en la informacion | citado en la evaluacion del autor |

La comparacion con otros modelos del mismo tamano o tarea distinta de las referencias anteriores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo comete errores; sus sugerencias son solo una indicacion para que un profesional sanitario las revise.
- Uso previsto excluido: **no esta destinado a diagnostico ni a tratamiento**; las salidas no deben interpretarse como decision clinica.
- Restricciones de la licencia HAI-DEF (seccion 3.2): no usar para los usos prohibidos de la Prohibited Use Policy, no usar de forma que una autoridad reguladora sanitaria considere a Google "fabricante" de un producto sanitario, y no vulnerar leyes aplicables. Google se reserva el derecho a restringir, incluso remotamente, el uso que considere contrario a los terminos.
- Quien redistribuya el fichero debe incluir estas restricciones en sus propios terminos, entregar copia de los terminos y conservar el fichero NOTICE.
- El repositorio pertenece a un autor no afiliado a Google; Google no respalda la aplicacion Firstline. Todo el credito del modelo es de Google.
- Sesgos documentados: no disponible en la informacion proporcionada; por el dominio, puede amplificar sesgos presentes en datos clinicos y en textos de admision.
- Riesgo de alucinacion: elevado en un contexto sanitario; el autor advierte explicitamente de que el modelo se equivoca.
- Idiomas limitados a arabe e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La evaluacion se basa en casos sinteticos; no se han divulgado resultados de benchmarks estandar en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia publica de adopcion.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/remoteHaus/medgemma-2-e4b-it-litertlm
- Repositorio de origen (LiteRT): https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Dataset de evaluacion del autor: https://huggingface.co/datasets/remoteHaus/firstline-medgemma-arabic-intake
- Analisis del autor (MedGemma vs Falcon en admision en arabe): https://research.firstline.care/medgemma-vs-falcon-arabic/
- Aplicacion Firstline: https://firstline.care
