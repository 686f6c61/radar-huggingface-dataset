# yassinchakouk/sawt-site

## Resumen
Sawt (صوت, "sonido" en arabe) es una aplicacion web de una sola pagina acompanada de un pequeno servidor Python que convierte texto en voz (TTS) mediante Piper, un motor de sintesis neuronal ligero. El autor, yassinchakouk, lo publica como Space de Hugging Face con SDK Docker, pensado para un uso privado de un usuario y "dos o tres amigos" sin cuentas ni inicio de sesion: el acceso se protege mediante una ruta secreta larga (`SITE_TOKEN`).

No es un modelo entrenado dentro del repositorio, sino un envoltorio de inferencia sobre voces Piper ya entrenadas: incluye una voz arabe (`ar_JO-kareem-medium.onnx` y su `.onnx.json`, 63 MB) y permite subir nuevas voces Piper desde la propia pagina. La interfaz es solo en arabe y esta disenada para funcionar en un host gratuito de aproximadamente 0,5 GB de RAM y 1 vCPU, con el modelo cargado en memoria ocupando unos 300 MB.

Su relevancia practica es la de un ejemplo minimalista de despliegue de TTS neuronal abierto en un entorno de recursos muy limitados: tres dependencias (`piper-tts`, `flask`, `gunicorn`), una unica ruta de accesso, y mediciones declaradas de unos 0,29 s en caliente para una frase arabe de 6,8 s de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Envoltorio servidor de TTS sobre Piper (modelo neuronal VITS exportado a ONNX) |
| Parametros totales | No disponible (la voz `ar_JO-kareem-medium` se distribuye como fichero ONNX de 63 MB; no se indica el numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; limite de 600 caracteres por peticion de sintesis |
| Tipos de cuantizacion | No disponible (corresponde a la variante "medium" de la voz Piper; no se especifica cuantizacion) |
| Idiomas soportados | Arabe (voz `ar_JO-kareem-medium`, jordana); admite cualquier voz Piper que se suba, pero la interfaz es solo en arabe |
| Licencia | No disponible |
| Formato de pesos | ONNX (`*.onnx`) acompanado de `*.onnx.json` |

## Arquitectura y entrenamiento
El proyecto no entrena ni clona voces: el autor indica explicitamente que el entrenamiento y el clonado requieren GPU y quedan fuera del repositorio (realizados en Colab). El servidor solo ejecuta voces Piper ya entrenadas. Piper es un sistema de sintesis de texto a voz basado en modelos neuronales del tipo VITS exportados a ONNX, con un fichero de configuracion JSON asociado a cada voz que define el vocabulario fonetico y los parametros de inferencia.

La parte software es un unico fichero `app.py` con Flask y `piper-tts`, servido en produccion con `gunicorn -w 1 --threads 2 -t 120`, mas `Procfile`, `start.sh` y `Dockerfile` como tres formas de arranque. El control de acceso se implementa mediante el segmento de ruta `SITE_TOKEN`: sin el token, la peticion devuelve 404; si la variable no se define, el servidor genera un token y lo imprime. Existe un endpoint `/healthz` que responde `ok`. No hay sistema de cuentas, base de datos ni registro de los textos introducidos.

## Capacidades
- Sintesis de voz a partir de texto en arabe con la voz `ar_JO-kareem-medium`, hasta 600 caracteres por peticion.
- Reproduccion en la propia pagina y descarga del resultado en formato `.wav`.
- Listado y seleccion de voces disponibles desde la interfaz.
- Subida de nuevas voces Piper (`.onnx` y `.onnx.json`) desde la pagina, con aparicion inmediata en la lista.
- Cambio de voz en caliente al seleccionar otra voz cargada.
- Accesibilidad verificada con teclado: la lista de voces, el cuadro de texto, el boton «اسمع», el reproductor y el enlace de descarga son alcanzables con Tab, con anillo de foco visible y anuncio de estado mediante `aria-live`.
- No soporta clonado de voz ni entrenamiento de modelos nuevos.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un LLM).

## Casos de uso
- Lectura de textos cortos en arabe para uso personal o de un grupo reducido: el despliegue con un unico token en la ruta permite compartir un enlace privado sin gestionar cuentas, y el limite de 600 caracteres encaja con parrafos breves o mensajes.
- Generacion de notas de voz para mensajeria: se pega el texto, se sintetiza y se descarga el `.wav` para enviarlo por aplicaciones de mensajeria, lo que resulta adecuado porque la pagina ofrece descarga directa y la sintesis tarda 0,29 s en caliente para 6,8 s de audio.
- Prototipado de interfaces accesibles en arabe: el proyecto ya implementa navegacion completa por teclado y anuncios `aria-live`, por lo que sirve como base para probar TTS en lectores de pantalla o en productos orientados a accesibilidad.
- Evaluacion comparativa de voces Piper: al permitir subir ficheros `.onnx` y `.onnx.json`, se pueden cargar distintas voces del catalogo `rhasspy/piper-voices` y escuchar la misma frase con cada una antes de fijar una voz definitiva.
- Demostracion docente o taller sobre TTS neuronal: el stack minimo (Flask + piper-tts + gunicorn) y el despliegue en un plan gratuito de 0,5 GB permiten explicar el ciclo completo de inferencia TTS sin infraestructura GPU.
- Integracion como microservicio interno de locucion: el endpoint detras de `SITE_TOKEN` puede consumirse desde otro servicio para convertir textos dinamicamente, teniendo en cuenta que la arquitectura Gunicorn con un solo worker serializa el uso de la voz.
- Pruebas de robustez de acceso: el comportamiento 404 sin token y la regeneracion del token al cambiarlo ofrecen un caso realista para validar controles de acceso basados en URL secreta en entornos de pruebas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor si reporta mediciones de funcionamiento en su maquina de compilacion:

| Medida | Valor reportado |
|---|---|
| Frase arabe (6,8 s de audio): tiempo en frio | 0,71 s |
| Frase arabe (6,8 s de audio): tiempo en caliente | 0,29 s (aproximadamente 4 % del tiempo real) |
| Memoria residente con la voz media arabe cargada | Aproximadamente 300 MB |
| Tamano de la voz incluida | 63 MB |
| Carga de la voz tras suspender el host | Aproximadamente 0,4 s en la maquina de prueba, mas el arranque en frio del host |

## Requisitos de hardware
- VRAM: no aplica para el objetivo declarado; la inferencia con Piper se ejecuta en CPU. No se especifica el uso de GPU.
- Memoria RAM: aproximadamente 300 MB residentes con la voz media arabe cargada; el host objetivo ofrece unos 0,5 GB de RAM y 1 vCPU.
- Workers: un unico worker Gunicorn, porque cada worker carga su propia copia de la voz y dos copias no caben en 0,5 GB.
- GPU recomendadas: no disponibles; el proyecto no requiere GPU para inferencia (solo el entrenamiento y el clonado de voces quedan fuera y se hacen en Colab).
- Opciones de despliegue: Python directo (`python3 app.py`), `gunicorn` con el `Procfile`, `start.sh` o `Dockerfile`; destino previsto, Railway con plan gratuito y acceso en `https://<app>.up.railway.app/<SITE_TOKEN>/`.
- Latencia y throughput: 0,71 s en frio y 0,29 s en caliente para 6,8 s de audio en la maquina de prueba; el autor estima que 1 vCPU atiende a unos pocos usuarios por turnos.
- Consideraciones del plan gratuito: el host se duerme por inactividad, la primera peticion tras despertar tarda varios segundos y las voces subidas por la pagina se pierden al reiniciar el host, ya que el sistema de ficheros no persiste.

## Comparativa con modelos similares

| Aspecto | Sawt (este Space) | Piper (`rhasspy/piper`) | Servidores TTS gestionados (por ejemplo, APIs comerciales de TTS) |
|---|---|---|---|
| Naturaleza | Aplicacion web envoltorio de Piper | Motor TTS ONNX con catalogo de voces | Servicio en la nube |
| Parametros | No disponible (voz ONNX de 63 MB) | Depende de la voz (pequena, media) | No disponible |
| Contexto / limite | 600 caracteres por peticion | Sin limite fijo de caracteres en la libreria | Depende del proveedor |
| Rendimiento | 0,29 s en caliente para 6,8 s de audio (maquina de prueba) | No disponible | No disponible |
| Licencia | No disponible | Voces publicadas por Piper; licencias variables segun voz | Propietaria |
| Disponibilidad | Space Docker + despliegue propio via `Procfile`/`Dockerfile` | Libreria y catalogo de voces en Hugging Face | Comercial |

## Limitaciones y advertencias
- No hay datos publicados de licencia, autorias de las voces ni condiciones de uso comercial; la redistribucion o uso en produccion no esta documentado en la ficha del Space.
- La interfaz es solo en arabe de forma deliberada; no esta traducida ni localizada.
- El acceso se basa en un unico token en la ruta (`SITE_TOKEN`), sin autenticacion por usuario, sin base de datos y sin limitacion de tasa: si el enlace se filtra, cualquiera puede consumir la CPU y no hay otra medida que cambiar el token y redesplegar.
- Las voces subidas por la pagina no persisten si el host reinicia; para conservarlas hay que incorporarlas a `voices/` y volver a desplegar.
- No se registra lo que el usuario escribe, pero tampoco hay controles de privacidad adicionales ni auditoria.
- El limite de 600 caracteres por peticion obliga a trocear textos largos, con la perdida de prosodia entre fragmentos que ello implica.
- El host gratuito se suspende por inactividad: la primera peticion tras el letargo acumula la carga de la voz y el arranque en frio del host.
- Un solo worker limita la concurrencia; dos usuarios simultaneos pueden serializar la generacion.
- No soporta clonacion de voz ni entrenamiento de voces nuevas dentro del despliegue.
- La calidad y cobertura linguistica dependen enteramente de la voz Piper seleccionada (jordana en el caso incluido); los sesgos o errores de pronunciacion de la voz no se documentan.

## Enlaces
- [Space en Hugging Face: yassinchakouk/sawt-site](https://huggingface.co/yassinchakouk/sawt-site)
- [Catalogo de voces Piper en Hugging Face](https://huggingface.co/rhasspy/piper-voices)
- [Voz arabe Piper `ar/ar_JO/kareem/medium`](https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/medium)
- Repositorio de codigo, paper, blog y demo: no disponibles en la informacion proporcionada.
