# olaverse/YellowMIST-Switch-1.0

## Resumen

YellowMIST Switch 1.0 es una familia de modelos de identificacion de idioma a nivel de caracter, disenada para texto con cambio de codigo (code-switching), es decir, mensajes en los que se alternan idiomas a mitad de frase. Lo desarrolla el autor olaverse y se publica bajo licencia Apache-2.0. El modelo resuelve el problema de etiquetar que idioma corresponde a cada palabra en textos multilingues, algo habitual en comunicacion informal en Africa, Asia y America Latina, donde se mezclan lenguas locales con ingles o frances.

Tecnicamente no es un modelo generativo, sino un token-classification de tipo encoder y caracter-level, con un tamano de aproximadamente 15 millones de parametros por submodelo. La familia se organiza en 12 carpetas, cada una entrenada sobre un grupo de escrituras o regiones (WA, ESA, AMR, AP, EU, AR, INN, INS, CY, ET, OA y SEA), y en conjunto cubre mas de 400 codigos de idioma ISO 639-3. Su orientacion es el despliegue en dispositivo (on-device), con pesos en pytorch, ONNX y safetensors.

La relevancia actual reside en que ofrece identificacion de idioma granular para lenguas de bajos recursos que rara vez aparecen en modelos grandes, y lo hace con un coste computacional minimo. La libreria `yellowmist` (Python y JavaScript) selecciona automaticamente la carpeta adecuada segun el idioma y ejecuta el submodelo correspondiente en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de caracter (character-level) |
| Parametros totales | aproximadamente 15M por submodelo (12 submodelos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos pytorch, ONNX y safetensors) |
| Idiomas soportados | mas de 400 codigos ISO 639-3 (abk, abq, ace, ady, afr, agu, ... zyb) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, pytorch |

## Arquitectura y entrenamiento

La familia se compone de 12 submodelos encoder de tipo character-level, cada uno especializado en un grupo de escrituras o regiones geograficas. El enfoque a nivel de caracter permite manejar alfabetos diversos y texto sin segmentacion previa, algo especialmente util en lenguas con escrituras no latinas (arabiga, cirilica, indicas, etiopico, tailandesa, etc.). Cada carpeta del repositorio contiene los mismos ficheros y su propia model card con resultados.

Los modelos base declarados son los distintos `YellowMIST-Encoder-15M-*` (WA, ESA, AMR, AP, EU, INN, INS, CY, ET, OA, SEA), sobre los que se ha hecho un finetune para la tarea de identificacion de idioma por token. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo de clasificacion y no generativo. La innovacion principal es la organizacion por grupos de escritura y el caracter-level, que reduce el vocabulario y facilita el despliegue en dispositivo.

## Capacidades

- Identificacion de idioma a nivel de palabra o token en texto con cambio de codigo.
- Etiquetado de secuencias (token-classification) sobre mas de 400 idiomas.
- Manejo de multiples escrituras: latina, arabe, cirilica, indicas del norte y del sur, etiopico, griega, hebrea, georgiana, armenia, thaana, tailandesa, lao, jemer, birmana y tibetana.
- Ejecucion en dispositivo mediante la libreria `yellowmist` en Python y JavaScript.
- Seleccion automatica del submodelo segun el idioma de entrada.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Moderacion de contenido multilingue: detectar el idioma de cada fragmento de un mensaje para aplicar filtros o politicas por lengua en plataformas sociales con usuarios que mezclan idiomas.
- Analitica de conversaciones de atencion al cliente: etiquetar que idioma usa el usuario en cada turno para enrutar la conversacion al agente o al modelo adecuado.
- Procesamiento de lenguaje natural para lenguas de bajos recursos: preprocesar corpus donde conviven lenguas locales y lenguas coloniales (ingles, frances, portugues) antes de tareas posteriores como traduccion o analisis de sentimiento.
- Localizacion y control de calidad: verificar en pipelines de traduccion que los segmentos generados mantienen el idioma esperado y no se han filtrado fragmentos en otra lengua.
- Investigacion sociolinguistica: cuantificar la frecuencia y los patrones de cambio de codigo en corpus de habla informal.
- Procesamiento en el borde (edge): integrar el modelo en aplicaciones moviles o de escritorio sin conexion, gracias a su tamano de 15M por submodelo y a los formatos ONNX y safetensors.
- Enriquecimiento de datasets: anotar automaticamente el idioma por token en grandes volumenes de texto para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB por submodelo de 15M de parametros en fp32; aun menos con cuantizacion u ONNX.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en dispositivos moviles o embebidos.
- Opciones de despliegue: libreria `yellowmist` (Python y JavaScript), ONNX Runtime, PyTorch; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST Switch 1.0 | aprox. 15M por submodelo | no disponible | mas de 400 | Apache-2.0 | Identificacion de idioma character-level on-device |
| fastText lid.176 | no disponible | no aplica | 176 | MIT | Identificacion de idioma a nivel de frase |
| GlotLID | no disponible | no aplica | mas de 2000 | Apache-2.0 | Identificacion de idioma a nivel de documento |
| CLD3 (Chrome) | no disponible | no aplica | aprox. 160 | BSD-3 | Identificacion de idioma en navegador |

La comparacion con estos modelos es orientativa: YellowMIST Switch se distingue por su granularidad a nivel de token y por el soporte de cambio de codigo, mientras que fastText, GlotLID y CLD3 estan pensados principalmente para clasificar frases o documentos completos.

## Limitaciones y advertencias

- Modelo de clasificacion, no generativo: no produce texto ni responde a instrucciones.
- Riesgo de confusion en textos muy cortos o en lenguas cercanas dentro del mismo grupo de escritura.
- La cobertura de idiomas depende del submodelo seleccionado; una eleccion incorrecta de carpeta degrada el resultado.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las model cards de cada subcarpeta por si anaden condiciones adicionales.
- No se especifican limites de longitud de contexto ni de rendimiento en produccion; conviene validar con datos propios antes de desplegar.
- Al ser una publicacion reciente (diciembre de 2026) y con cero descargas, carece de validacion externa por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Model cards por region: WA/README.md, ESA/README.md, AMR/README.md, AP/README.md, EU/README.md, AR/README.md, INN/README.md, INS/README.md, CY/README.md, ET/README.md, OA/README.md, SEA/README.md (dentro del repositorio)
- Modelos base: olaverse/YellowMIST-Encoder-15M-WA, olaverse/YellowMIST-Encoder-15M-ESA, olaverse/YellowMIST-Encoder-15M-AMR, olaverse/YellowMIST-Encoder-15M-AP, olaverse/YellowMIST-Encoder-15M-EU, olaverse/YellowMIST-Encoder-15M-INN, olaverse/YellowMIST-Encoder-15M-INS, olaverse/YellowMIST-Encoder-15M-CY, olaverse/YellowMIST-Encoder-15M-ET, olaverse/YellowMIST-Encoder-15M-OA, olaverse/YellowMIST-Encoder-15M-SEA
