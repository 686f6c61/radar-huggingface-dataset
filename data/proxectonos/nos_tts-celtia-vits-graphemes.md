# proxectonos/Nos_TTS-celtia-vits-graphemes

## Resumen

Celtia es un modelo de sintesis de voz (text-to-speech) en gallego desarrollado por el Proxecto Nos de la Universidade de Santiago de Compostela. Se trata de un modelo VITS entrenado desde cero con la libreria Coqui TTS sobre el corpus Nos_Celtia-GL, formado por grabaciones de una locutora profesional. El modelo genera voz femenina en gallego directamente a partir de grafemas, sin necesidad de transcripcion fonetica previa.

Con una arquitectura VITS orientada a sintesis end-to-end, Celtia cubre una carencia importante de recursos TTS de calidad para el gallego, una lengua con escasa representacion en herramientas de sintesis neuronal. Su licencia Apache 2.0 y su integracion con Coqui TTS lo hacen utilizable tanto en investigacion como en aplicaciones de produccion, aunque el acceso al repositorio esta sujeto a la aceptacion de unos terminos y condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis end-to-end neuronal, Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints Coqui TTS (.pth) con config.json; tamano del repo 1.0 GB |

## Arquitectura y entrenamiento

Celtia emplea la arquitectura VITS (paper arXiv:2106.06103), un modelo de sintesis neuronal end-to-end que combina un codificador de texto, un prior variacional y un generador adversarial con decoder de flujo para producir audio directamente desde la entrada textual. El entrenamiento se realizo desde cero con la libreria Coqui TTS sobre el corpus Nos_Celtia-GL, que contiene 20.000 frases grabadas por una locutora profesional; de ellas se utilizaron 13.000 frases (15,5 horas de audio) para entrenar el modelo.

Una caracteristica tecnica destacable es que el modelo opera directamente sobre grafemas, de modo que no requiere conversion a fonemas. Para mejorar la calidad de la entrada se recomienda normalizar el texto con la herramienta Cotovia (disponible para Debian), que gestiona abreviaturas, numeros y otros fenomenos textuales antes de la sintesis.

## Capacidades

- Sintesis de voz femenina en gallego a partir de texto escrito en grafemas.
- Generacion de audio end-to-end sin pipeline fonetico intermedio.
- Normalizacion de texto opcional mediante Cotovia para entradas con numeros o abreviaturas.
- Integracion con la libreria Coqui TTS tanto por linea de comandos como desde Python.
- No soporta tool calling, agentes, vision ni razonamiento multimodal.
- Capacidad multilingue limitada al gallego (idioma unico declarado).

## Casos de uso

- Lectura de contenidos web en gallego: el modelo puede convertir articulos, noticias o entradas de blog en audio para versiones accesibles o podcasts, aprovechando su entrenamiento especifico en gallego.
- Asistentes de voz para administracion publica: integracion en sistemas de atencion ciudadana en gallego, donde la disponibilidad de voces neuronales de calidad es escasa.
- Audiolibros y narracion: generacion de narraciones sinteticas para materiales educativos o literarios en gallego, con normalizacion previa mediante Cotovia para tratar cifras y abreviaturas.
- Sistemas de accesibilidad: conversion de texto a voz para personas con discapacidad visual en entornos gallegohablantes, desplegable en local con Coqui TTS.
- Prototipado de interfaces conversacionales: pruebas de concepto de IVR o chatbots con salida de voz en gallego antes de invertir en voces comerciales.
- Investigacion en TTS de bajos recursos: linea base reproducible (licencia Apache 2.0) para experimentos de sintesis en lenguas minoritarias o para comparar tecnicas de normalizacion textual.
- Dooblaje y locucion de bajo coste: generacion de borradores de locucion para videos institucionales o materiales formativos en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 1.0 GB, lo que sugiere requisitos moderados de memoria, pero no se especifica una cifra.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; los modelos VITS de Coqui TTS suelen ejecutarse en GPU de gama media y tambien en CPU, aunque no se confirma en la documentacion.
- Opciones de despliegue: Coqui TTS (libreria oficial, CLI y Python), con normalizacion previa mediante Cotovia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celtia (Nos_TTS-celtia-vits-graphemes) | VITS / Coqui TTS | Gallego | Apache 2.0 | Hugging Face (acceso con aceptacion de terminos) |
| Modelos TTS de Coqui (p. ej. voces multilingues de la libreria) | VITS / Coqui TTS | Multiples | Segun modelo | Coqui Model Zoo / Hugging Face |
| Otros TTS neuronales para lenguas ibericas (p. ej. euskera, catalan) | Varios | Lengua especifica | Varios | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento entre Celtia y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso al repositorio esta restringido mediante un formulario (gated): es necesario aceptar los terminos y condiciones y facilitar nombre, correo, institucion y pais.
- Los terminos de uso prohiben emplear el modelo para actividades ilegales, desinformacion, discurso de odio o vulneracion de derechos de terceros, y exigen no atribuir el desarrollo a entidades distintas del titular.
- El modelo se distribuye "tal cual", sin garantias, y el titular no garantiza la ausencia de sesgos o errores en el contenido generado.
- Idioma unico (gallego): no hay soporte para otras lenguas.
- Entrenado con una unica locutora (voz femenina), por lo que no cubre variedad de voces ni de acentos.
- El corpus de entrenamiento es limitado (15,5 horas), lo que puede afectar a la cobertura prosodica y a la naturalidad en dominios no vistos.
- Requiere normalizacion textual previa (Cotovia) para obtener buenos resultados con numeros, abreviaturas y simbolos.
- Riesgo de uso indebido para suplantacion de voz o deepfakes; los terminos lo restringen, pero no existe una salvaguarda tecnica descrita.
- No se han publicado benchmarks objetivos de calidad (MOS u otros) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/proxectonos/Nos_TTS-celtia-vits-graphemes
- Proxecto Nos: https://nos.gal/gl/proxecto-nos
- Corpus Nos_Celtia-GL: https://zenodo.org/record/7716958
- Coqui TTS: https://github.com/coqui-ai/TTS
- Demo Nós-TTS: https://tts.nos.gal/
- Space Galician TTS: https://huggingface.co/spaces/proxectonos/Nos_TTS_galician
- Cotovia: http://gtm.uvigo.es/en/transfer/software/cotovia/
- Paper VITS: https://arxiv.org/abs/2106.06103
