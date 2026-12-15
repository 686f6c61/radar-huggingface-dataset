# Refract-AI/refract-type-v1

## Resumen

Refract Type v1 es un modelo de generacion de tipografias desarrollado por Refract-AI que, a partir de unas pocas letras de muestra de una fuente, genera el resto de glifos como contornos vectoriales reales (comandos de dibujo), no como imagenes rasterizadas. Con 50,1 millones de parametros, es un transformer que lee las letras de ejemplo y emite comandos de contorno uno a uno, lo que permite obtener un archivo de fuente instalable (`.otf`) y SVG por caracter.

El modelo cubre latin basico (letras, digitos y simbolos ASCII), cirilico ruso y arabe, y se distribuye con pesos abiertos bajo una licencia personal, no comercial. Su relevancia radica en que automatiza una parte costosa del diseno tipografico: completar un alfabeto a partir de un diseno parcial, algo util para prototipado rapido de fuentes y experimentacion con diseno generativo.

El rendimiento es desigual: funciona bien en fuentes sans y monoespaciadas y falla en manuscritas y decorativas. En pruebas con fuentes no vistas, solo el 10 % de las letras generadas resultaron cercanas a las reales cuando no habia parientes en el conjunto de entrenamiento, frente al 52 % cuando si los habia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo sobre comandos de contorno |
| Parametros totales | 50.101.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en 32 bits) |
| Idiomas soportados | en, ru, ar (latin basico, cirilico ruso y arabe) |
| Licencia | refract-type-v1-personal-license (uso personal, no comercial) |
| Formato de pesos | safetensors (32-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer que recibe como entrada las letras de muestra y genera, de forma autoregresiva, comandos de contorno vectorial uno a uno. El resultado se exporta a SVG por caracter y a una fuente `.otf` instalable, por lo que la salida es geometria vectorial real y no una representacion de imagen.

El entrenamiento se realizo con 428.184 letras procedentes de 1.837 familias tipograficas, todas bajo la licencia SIL Open Font License 1.1. Se reservaron 197 familias para pruebas. El repositorio ocupa 0,2 GB e incluye el archivo `model.safetensors`. La descripcion de fuentes mediante texto es una funcion de la version alojada de Refract y no forma parte de esta release.

## Capacidades

- Generacion de contornos vectoriales de glifos a partir de unas pocas letras de muestra (por defecto H, n, o y e).
- Exportacion a SVG por caracter (nombrados por punto de codigo, por ejemplo `uni0041.svg`) y a fuente `.otf` instalable.
- Soporte de latin basico (letras, digitos y simbolos ASCII), cirilico ruso y arabe.
- Control de variedad en la generacion (`--variety`, de 0 a 1).
- Seleccion de caracteres y de scripts a generar mediante opciones de linea de comandos.
- Ejecucion en CPU; GPU opcional para mayor velocidad.
- No incluye kerning, hinting, letras latinas acentuadas ni familias negrita/cursiva.

## Casos de uso

- Prototipado de fuentes a partir de un diseno parcial: se proporcionan unas pocas letras de muestra y el modelo completa el alfabeto como primer borrador que despues se retoca en un editor tipografico.
- Generacion de fuentes sans y monoespaciadas para proyectos internos: es el tipo de fuente donde el modelo rinde mejor, con un 52 % de letras cercanas cuando hay parientes en entrenamiento.
- Creacion de fuentes de exhibicion para experimentacion de diseno: la opcion `--variety` permite explorar variantes mas libres, utiles en fases creativas.
- Generacion de glifos para alfabetos cirilico y arabe en contextos de investigacion: el modelo cubre ambos scripts, aunque en arabe las formas de union se guardan como SVG pero no se conectan en el `.otf`.
- Integracion en pipelines de diseno generativo: la salida en SVG por caracter facilita el procesado posterior y la inspeccion automatica de formas.
- Educacion y demostracion tecnica: el modelo ilustra generacion vectorial autoregresiva y sirve como base para experimentos academicos con pesos abiertos.

## Benchmarks y rendimiento

Evaluacion con cuatro letras de muestra (H, n, o, e) en 12 fuentes no vistas. Una letra se considera "cercana" cuando ambas formas se solapan al menos un 70 % (interseccion sobre union).

| Fuentes de prueba | Letras cercanas | Solapamiento medio |
|---|---|---|
| 6 fuentes sin pariente cercano en entrenamiento | 41 de 393 (10 %) | 0,42 |
| 6 fuentes con pariente en entrenamiento | 217 de 420 (52 %) | 0,67 |

La primera fila es la referencia mas justa para un diseno realmente nuevo. En fuentes manuscritas y de script, 0 de 131 letras resultaron cercanas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 50,1 millones de parametros en 32 bits, los pesos ocupan aproximadamente 200 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no hay requisitos especificos publicados; el modelo funciona en CPU y una GPU acelera la generacion.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del modelo.
- Opciones de despliegue: script `run.py` con PyTorch (`pip install -r requirements.txt`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. El modelo pertenece a una categoria especifica (generacion de fuentes vectoriales) para la que no se aportan alternativas en la documentacion.

## Limitaciones y advertencias

- Licencia personal: ni los pesos ni las fuentes generadas pueden usarse comercialmente. Para uso comercial hay que recurrir a la version alojada (Refract API o Photon Font Maker).
- Rendimiento bajo en fuentes manuscritas y de script: 0 de 131 letras cercanas.
- Peso desigual entre glifos: algunas letras salen mas gruesas o finas que sus vecinas.
- Fuentes decorativas y pesadas pueden producir formas rotas.
- Arabe: las formas de union se guardan como SVG pero no se conectan en el `.otf`, por lo que el texto arabe no se une en la fuente generada.
- Sin kerning, hinting, letras latinas acentuadas ni familias negrita/cursiva.
- Las letras de muestra se copian sin cambios en la fuente guardada, por lo que su licencia original sigue aplicando.
- Solo deben usarse fuentes sobre las que se tengan derechos.
- Riesgo de resultados poco fieles en disenos sin parientes en el conjunto de entrenamiento (10 % de letras cercanas).

## Enlaces

- Hugging Face: https://huggingface.co/Refract-AI/refract-type-v1
- Refract (sitio del autor): https://refract.nax.works
- Refract API: https://refract.nax.works
- Licencia: archivo LICENSE en el repositorio
- Creditos de fuentes: FONT_CREDITS.md en el repositorio
