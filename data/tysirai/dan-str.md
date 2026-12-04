# tysirai/DAN-STR

## Resumen

DAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/DAN-STR`. Implementa la arquitectura Decoupled Attention Network (DAN) descrita por Wang et al. en el articulo "Decoupled Attention Network for Text Recognition" (AAAI 2020, arXiv:1912.10205). No es un modelo de lenguaje: es un reconocedor de texto que toma una imagen de entrada y devuelve una secuencia de etiquetas de texto junto con sus probabilidades de confianza.

El modelo resuelve el problema de transcribir texto presente en imagenes naturales, tipicamente fotografias de letreros, senalizacion, productos o documentos capturados con camara, donde el texto aparece en condiciones no controladas (perspectiva, iluminacion, ruido). Con 18.231.967 parametros y un tamano de repositorio de 0,1 GB, es un modelo compacto pensado para inferencia eficiente.

La relevancia de esta publicacion reside en que TysirAI distribuye los pesos originales convertidos a su formato hosted y validados contra la implementacion DeepTextRecognition (DTR), con tolerancias de fidelidad documentadas. La licencia del codigo y de los pesos es MIT, aunque el repositorio original restringe el uso a fines de investigacion academica, una discrepancia relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoupled Attention Network (DAN) para reconocimiento de texto en escena |
| Parametros totales | 18.231.967 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

DAN (Decoupled Attention Network) es una arquitectura encoder-decoder para reconocimiento de texto que desacopla el alineamiento de la atencion del decodificador. En lugar de emplear atencion cruzada clasica entre el estado del decodificador y los mapas de caracteristicas visuales, DAN genera un mapa de alineamiento a partir de las propias caracteristicas de la imagen y lo utiliza como consulta, lo que segun el paper reduce el desalineamiento y mejora la robustez frente a texto irregular. El modelo consta de 18,2 millones de parametros, un tamano propio de un reconocedor ligero.

El entrenamiento documentado utiliza MJSynth y SynthText como conjuntos de entrenamiento, ambos datasets sinteticos de texto en escena ampliamente usados en STR. No se detalla en la informacion disponible el numero de tokens ni si hubo etapas de refinamiento con datos reales. Tampoco se especifica si se aplico RLHF o DPO, algo que no aplica a este tipo de modelo. Un detalle tecnico relevante es el rango de entrada: las imagenes se alimentan en [0, 1], siguiendo el codigo de entrenamiento original (cfgs_scene.py); la primera configuracion de DTR las normalizaba a [-1, 1], por lo que respetar el rango correcto es critico para reproducir los resultados.

## Capacidades

- Reconocimiento de texto en escena: transcribe texto contenido en imagenes naturales a una secuencia de etiquetas.
- Salida con confianza: devuelve, ademas de las etiquetas, un tensor de probabilidades por etiqueta (`text:probabilities`).
- Procesamiento por lotes: la interfaz declara dimension de batch B tanto en la entrada (`images`) como en las salidas.
- Integracion via API hosted: se carga con `tysirai.load("hf://tysirai/DAN-STR@v1")` y se invoca sobre imagenes.
- Manejo de texto irregular: la arquitectura DAN esta disenada para alinear caracteres en condiciones de perspectiva y curvatura.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre: es exclusivamente un reconocedor de imagen a texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo transcribe lineas de texto de imagenes de documentos, adecuado por su naturaleza image-to-text y su salida con probabilidades para filtrar transcripciones de baja confianza.
- Lectura de senalizacion y letreros en fotografias: reconocimiento de texto en escenas urbanas capturadas con camara movil, donde la arquitectura DAN maneja perspectiva e iluminacion irregular.
- Extraccion de texto en imagenes de productos: lectura de etiquetas, envases y embalajes para pipelines de catalogacion automatica, aprovechando el bajo coste computacional de sus 18,2 M de parametros.
- Preprocesado en sistemas OCR de mayor alcance: uso como modulo de reconocimiento dentro de un pipeline OCR completo (deteccion de regiones de texto + reconocimiento), integrado mediante la API de TysirAI.
- Analisis de imagenes de trafico: transcripcion de matriculas o paneles informativos en fotogramas de camaras, con la probabilidad de salida como senal para descartar lecturas dudosas.
- Investigacion academica en STR: reproduccion de resultados del paper AAAI 2020 con pesos convertidos y verificados contra DTR, util para experimentos comparativos de arquitecturas de reconocimiento.
- Moderacion y auditoria de contenido visual: deteccion y transcripcion de texto incrustado en imagenes subidas por usuarios para revision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano del modelo (18,2 M de parametros) y el repo de 0,1 GB; el consumo dominante sera el de las activaciones de imagen, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3060 y superiores.
- Opciones de despliegue: la via documentada es la libreria `tysirai` con carga desde Hugging Face (`hf://tysirai/DAN-STR@v1`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DAN-STR | 18,2 M | STR (imagen a texto) | no aplica | MIT (pesos); repo original solo investigacion | Hugging Face via TysirAI |
| CRNN (baseline clasico STR) | no disponible | STR | no aplica | variable | multiple |
| ASTER | no disponible | STR con rectificacion | no aplica | variable | codigo abierto |
| SAR (Show, Attend and Read) | no disponible | STR con atencion 2D | no aplica | variable | codigo abierto |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos declaran MIT para codigo y pesos, pero el README del repositorio original afirma que el proyecto es "solo para fines de investigacion academica". Conviene verificar antes de un uso comercial.
- Datos de entrenamiento de procedencia desconocida ("unknown"): no se puede garantizar el cumplimiento de licencias de los datasets MJSynth y SynthText en usos derivados.
- Riesgo de error en texto irregular: como todo reconocedor de escena, puede fallar con fuentes muy estilizadas, oclusiones severas, texto vertical o baja resolucion.
- Rango de entrada estricto: alimentar imagenes fuera de [0, 1] degrada la salida; la normalizacion a [-1, 1] de la primera configuracion de DTR no es la correcta para estos pesos.
- Idioma: no se documenta que alfabetos o idiomas cubre; el entrenamiento sintetico tipico de MJSynth/SynthText esta centrado en caracteres latinos.
- Sin soporte de generacion de texto ni razonamiento: no debe emplearse como modelo de lenguaje.
- Sesgos: no documentados en la informacion disponible; cabe esperar sesgos heredados de los datasets sinteticos (tipografias, fondos y composiciones artificiales).
- Fidelidad verificada solo contra DTR: las tolerancias (atol 0 para etiquetas, 1e-05 para probabilidades) se refieren a esa implementacion, no a una validacion extensa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DAN-STR
- Paper: https://arxiv.org/abs/1912.10205
- Codigo original: https://github.com/Wang-Tianwei/Decoupled-attention-network
- Pesos originales: https://drive.google.com/drive/folders/1MK0WUH-ofIPT4ZNTbcb0sburatJyEF1X?usp=sharing
