# Sneg0wo/Better-Brush

## Resumen

Better Brush 1.1.0 es una aplicacion de escritorio para Windows de rotoscopia y matting de video asistidos por IA, distribuida por el desarrollador Sneg0wo a traves de Hugging Face. No es un modelo de lenguaje ni un checkpoint unico: es un paquete de software (instalador, version portable, paneles para After Effects, Premiere Pro y EffectCraft) que orquesta modelos de segmentacion como SAM 2, SAM 3.1 y EfficientTAM para generar mascaras y mates por objeto a lo largo de secuencias de video, con un enfoque local-first: sin cuenta, sin telemetria y sin subir el material a servidores externos.

La version 1.1.0 anade Auto-Roto, que detecta los sujetos en el primer fotograma de cada plano y los rastrea como objetos independientes en una sola pasada; prompts de texto mediante SAM 3.1 (por ejemplo, escribir "the guitarist" y pulsar Text Segment); un tutorial integrado redisenado; avisos cuando un modelo elegido manualmente no cabe en la VRAM de la GPU; y un rastreo multi-sujeto aproximadamente 2,1 veces mas rapido con SAM 2 (52,8 s frente a 111,9 s en una prueba de 1080p, 5 sujetos y 40 fotogramas con SAM 2.1 Small en una RTX 5060 Laptop).

El repositorio ocupa 36,6 GB, lo que refleja que incluye los pesos de los modelos junto con los instaladores. La licencia es FSL-1.1-MIT, source-available y con conversion a MIT en 2028.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo unico; aplicacion que integra modelos de segmentacion de video e imagen (SAM 2, SAM 3.1, EfficientTAM) para rotoscopia y matting |
| Parametros totales | No disponible (depende del modelo seleccionado internamente; la card menciona SAM 2.1 Small en sus pruebas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana temporal de video no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (interfaz en ingles; prompts de texto solo via SAM 3.1) |
| Licencia | FSL-1.1-MIT (source-available; pasa a MIT en 2028) |
| Formato de pesos | No disponible; distribucion mediante instalador .exe + partes .bin (Windows), zip portable y paquetes de paneles |

## Arquitectura y entrenamiento

Better Brush no entrena un modelo propio: es una capa de aplicacion y automatizacion sobre modelos de segmentacion promptables. La segmentacion por clic o caja se delega en SAM 2 (en sus pruebas, SAM 2.1 Small), el rastreo de un objeto o de multiples objetos usa el modulo de seguimiento de SAM 2, y la segmentacion por texto natural se resuelve con SAM 3.1, que requiere GPU con CUDA, el paquete `sam3` y un checkpoint con acceso restringido (gated). EfficientTAM aparece como alternativa apoyada en el flujo de un solo objeto. No hay datos publicados sobre datos de entrenamiento, numero de tokens o fases de ajuste porque el producto no publica un modelo base entrenado por el autor.

La innovacion de la 1.1.0 es de ingenieria de inferencia: Auto-Roto evita recargar el video por cada sujeto y rastrea todos los objetos de un plano en una sola pasada con SAM 2, lo que reduce el tiempo de rastreo. Ademas, la seleccion manual de modelo se valida contra la VRAM disponible antes de ejecutar, de modo que se muestra un aviso en lugar de fallar. Todo el procesamiento ocurre en local y la aplicacion puede gestionar su propio entorno Python (`.bb-env`) si la maquina no lo tiene instalado.

## Capacidades

- Rotoscopia automatica de multiples sujetos en un plano mediante Auto-Roto.
- Segmentacion y rastreo de objetos a lo largo de secuencias de video con mascaras editables.
- Matting (separacion de objeto y fondo) para composicion.
- Prompts por texto en lenguaje natural con SAM 3.1 (por ejemplo "the guitarist"), sujetos a GPU CUDA, paquete `sam3` y checkpoint con permisos.
- Prompting clasico por clic y caja con SAM 2 y EfficientTAM.
- Paneles de integracion dentro de After Effects, Premiere Pro (versiones 2022-2025) y EffectCraft 0.17.0.
- Tutorial interactivo integrado y avisos de compatibilidad de VRAM.
- Procesamiento completamente local, sin cuentas ni telemetria.
- No es una capacidad: no genera texto, no hace razonamiento simbolico, no tiene tool calling ni agentes conversacionales.

## Casos de uso

- Rotoscopia de personajes en planos largos: Auto-Roto detecta los sujetos en el primer fotograma y los rastrea en una unica pasada, lo que reduce el tiempo de trabajo manual en planos con varios objetos en movimiento.
- Aislamiento de sujetos con prompt de texto: el flujo con SAM 3.1 permite seleccionar "el guitarrista" sin definir cajas, util en material con varios actores o elementos repetidos.
- Composicion sobre fondo nuevo en After Effects: el panel de AE entrega las mascaras y el mate directamente en la composicion, evitando exportar e importar intermedios.
- Limpieza y montaje en Premiere Pro: los paneles permiten aplicar mates y segmentaciones en el flujo de edicion sin salir del editor.
- VFX para produccion audiovisual independiente: el procesado local sin enviar material a la nube encaja con material sujeto a confidencialidad o derechos.
- Trabajo en maquinas sin entorno Python: la aplicacion crea su propio `.bb-env` con `Install Everything.bat`, lo que simplifica despliegues en estaciones de teletrabajo.
- Experimentacion rapida con SAM 2.1 Small en GPU de portatil: la prueba publicada con 5 sujetos en 1080p y 40 fotogramas se ejecuto en una RTX 5060 Laptop en aproximadamente 53 s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible referidos a metricas de calidad (IoU, F-measure, J&F). El unico dato cuantitativo publicado es de rendimiento de rastreo multi-sujeto:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Rastreo multi-sujeto 1.0.2 | 1080p, 5 sujetos, 40 fotogramas, SAM 2.1 Small, RTX 5060 Laptop | 111,9 s |
| Rastreo multi-sujeto 1.1.0 | misma configuracion | 52,8 s (aproximadamente 2,1x mas rapido, aproximadamente 53 % menos tiempo) |

## Requisitos de hardware

- Sistema operativo: Windows (instalador y build portable).
- GPU: no se publican minimos por modelo. SAM 3.1 requiere GPU con CUDA; el resto de modelos funcionan segun el modelo elegido, y la aplicacion avisa si la VRAM disponible es insuficiente.
- Referencia medida: SAM 2.1 Small sobre una RTX 5060 Laptop con video 1080p de 5 sujetos y 40 fotogramas.
- VRAM estimada por cuantizacion: no disponible.
- Compatibilidad con GPU consumer: si, con SAM 2.1 Small al menos; el resto de combinaciones no esta documentado.
- Opciones de despliegue: instalador grafico para Windows (`.exe` + dos `.bin`), build portable (zip de unos 4,5 GB), paneles independientes para After Effects, Premiere Pro y EffectCraft, y un entorno Python gestionado (`.bb-env`).
- Latencia y throughput: los unicos datos publicados son los de la prueba de rastreo citada anteriormente.

## Comparativa con modelos similares

| Producto | Tipo | Licencia | Plataforma | Procesado local | Dato relevante |
|---|---|---|---|---|---|
| Better Brush 1.1.0 | Aplicacion de rotoscopia con SAM 2 / SAM 3.1 / EfficientTAM | FSL-1.1-MIT | Windows | Si | 52,8 s para rastrear 5 sujetos en 40 fotogramas 1080p (SAM 2.1 Small, RTX 5060 Laptop) |
| SAM 2 (Meta, uso directo) | Modelo de segmentacion de video | Licencia de Meta para SAM | Biblioteca Python | Si | No incluye flujo de rotoscopia ni paneles de edicion |
| SAM 3.1 (uso directo) | Modelo de segmentacion por texto | Checkpoint con acceso restringido | Biblioteca Python, CUDA | Si | Requiere tramitar acceso y el paquete `sam3` |
| EfficientTAM | Modelo de segmentacion eficiente | No disponible | Biblioteca Python | Si | En Better Brush se usa en la ruta de un solo objeto |

## Limitaciones y advertencias

- Solo Windows: no hay builds para macOS ni Linux.
- SAM 3.1 exige GPU CUDA, el paquete `sam3` y un checkpoint con permisos; sin esos elementos los prompts de texto no estan disponibles.
- La distribucion del instalador en tres ficheros (`.exe` mas dos `.bin`) es obligatoria; omitir alguno impide la instalacion.
- La licencia FSL-1.1-MIT es source-available y no permisa todos los usos comerciales hasta su conversion a MIT en 2028; conviene revisar los terminos antes de usarla en produccion.
- No se publican idiomas, metricas de calidad ni requisitos minimos por modelo, lo que dificulta evaluar la precision del matting en casos concretos.
- El rastreo puede degradarse en oclusiones largas, cambios de iluminacion o sujetos que entran y salen del plano; la card no ofrece datos al respecto.
- El repositorio de 36,6 GB obliga a prever espacio en disco y ancho de banda.
- La aplicacion no es un modelo de lenguaje ni una API: no hay endpoint estandar, ni soporte de tool calling, ni versionado de pesos independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sneg0wo/Better-Brush
- Codigo fuente y documentacion: https://github.com/SnegOwo/Better-Brush
- Instalador 1.1.0 Windows: https://huggingface.co/Sneg0wo/better-brush/resolve/main/installer/BetterBrush-1.1.0-Windows-Setup.exe?download=true
- Parte 1 del instalador: https://huggingface.co/Sneg0wo/better-brush/resolve/main/installer/BetterBrush-1.1.0-Windows-Setup-1.bin?download=true
- Parte 2 del instalador: https://huggingface.co/Sneg0wo/better-brush/resolve/main/installer/BetterBrush-1.1.0-Windows-Setup-2.bin?download=true
- Version portable: https://huggingface.co/Sneg0wo/better-brush/resolve/main/portable/BetterBrush-1.1.0-Windows.zip?download=true
- Panel After Effects: https://huggingface.co/Sneg0wo/better-brush/resolve/main/panels/BetterBrush-AfterEffects-Setup-1.0.2.exe?download=true
- Panel Premiere Pro: https://huggingface.co/Sneg0wo/better-brush/resolve/main/panels/BetterBrush-PremierePro-Setup-1.0.2.exe?download=true
- Panel EffectCraft: https://huggingface.co/Sneg0wo/better-brush/resolve/main/panels/BetterBrush-EffectCraft-Setup-1.0.2.cmd?download=true
- Sumas de comprobacion SHA256: https://huggingface.co/Sneg0wo/better-brush/resolve/main/SHA256SUMS-1.1.0.txt
