# smartypantsnet/sp-cpu-images

## Resumen

`smartypantsnet/sp-cpu-images` no es un modelo de inteligencia artificial, sino un repositorio de imagenes de disco y kernel empaquetadas para su uso en una maquina virtual sellada. Lo publica el autor `smartypantsnet` como parte de la aplicacion de escritorio Smarty Pants para macOS, que delega en estas imagenes la ejecucion de tareas en CPU dentro de un entorno aislado. El repositorio ocupa 7,0 GB y contiene artefactos nombrados por su hash SHA-256, no pesos de red neuronal.

Cada fichero corresponde a una imagen de arranque de Alpine Linux 3.23.8 para arquitectura arm64, junto con capas incrementales (imagen de codigo, imagen de desarrollo e imagen de navegador) construidas a partir de paquetes de los repositorios main y community de Alpine. La aplicacion y su ayudante de VM verifican que los bytes de cada fichero coincidan con los hashes fijados en el repositorio GitHub del proyecto, de modo que el contenido es reproducible y auditable.

Su relevancia es de infraestructura, no de modelado: sirve como sandbox de ejecucion para tareas de CPU (compilacion, scripts, navegacion automatizada) dentro de una aplicacion de escritorio. No hay arquitectura transformer, parametros, contexto ni capacidades de generacion de lenguaje que evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; son imagenes de disco y kernel para VM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (cada componente bajo su propia licencia: kernel linux-virt GPL-2.0, Chromium BSD-3-Clause y otras, paquetes Alpine bajo sus licencias respectivas) |
| Formato de pesos | no disponible (artefactos de imagen de disco y kernel, nombrados por SHA-256) |
| Tamano del repositorio | 7,0 GB |
| Plataforma | arm64 (aarch64) |
| Base del sistema | Alpine Linux 3.23.8, kernel `acb635444e1e736363865c903225e739010ad79e1db51caa17b8f6aa363124a6` (linux-virt) |

## Arquitectura y entrenamiento

No aplica: no existe entrenamiento ni arquitectura de red neuronal. El contenido son imagenes de arranque de Alpine Linux 3.23.8 para arm64, derivadas del tarball `alpine-netboot-3.23.8-aarch64.tar.gz`. Sobre esa base se publican tres imagenes incrementales:

- Imagen de codigo (`5506603a439c1e226d394948864e95a6c162ae0b0080b6d38dfa5b476da60247`), construida por `scripts/cpu-sandbox/build_code_image.py` a partir del initramfs netboot de Alpine y los paquetes de main de Alpine v3.23 listados en su fichero `.pins.json`.
- Imagen de desarrollo (`81ea269541ebec38cd9ef616921b2fefaefa96cfa67335ace887efc368ac78e7`), que anade git, pip, npm, certificados CA, los modulos vsock del kernel fijado y el shim de internet del invitado.
- Imagen de navegador (`1fa8daca3df3d59953a1d1520b7ee0d0a552786412fef7c5d2ab2d48183d8cf6`), que anade Chromium, una fuente y el verificador de paginas.

La innovacion tecnica es el modelo de integridad: cada fichero se nombra por su SHA-256 y la aplicacion rechaza cualquier artefacto cuyos bytes no coincidan con los pines del repositorio `github.com/Howcanio/smarty-pants` (carpeta `scripts/cpu-sandbox`). Los paquetes incluidos quedan documentados en ficheros `.pins.json` con sus fuentes en el arbol aports de Alpine.

## Capacidades

- Ejecucion de trabajos de CPU en una VM sellada y aislada del sistema anfitrion.
- Entorno de compilacion y ejecucion de scripts (imagen de codigo).
- Entorno de desarrollo con git, pip y npm (imagen de desarrollo).
- Navegacion automatizada con Chromium y verificacion de paginas (imagen de navegador).
- Comunicacion con el anfitrion mediante modulos vsock del kernel y un shim de internet del invitado.
- Verificacion criptografica de integridad de cada artefacto por SHA-256.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, tool calling ni capacidades multilingues propias de un modelo de lenguaje.

## Casos de uso

- Sandbox de ejecucion de codigo no confiable: la imagen de codigo permite ejecutar scripts de usuario dentro de una VM arm64 aislada, con el kernel y los paquetes fijados por hash, reduciendo el riesgo de escape al anfitrion.
- Entorno de desarrollo reproducible: la imagen de desarrollo incluye git, pip y npm con versiones fijadas, util para que la aplicacion compile o instale dependencias sin depender del estado del sistema del usuario.
- Automatizacion de navegacion web: la imagen de navegador con Chromium y verificador de paginas sirve para tareas de scraping controlado o comprobacion de paginas dentro del sandbox.
- Auditoria de cadena de suministro: al nombrar cada fichero por su SHA-256 y publicar los `.pins.json`, un tercero puede verificar que los paquetes instalados coinciden con los declarados.
- Reproduccion de entornos en CI: los artefactos pueden descargarse y arrancarse en hosts arm64 para reproducir fallos reportados por usuarios de la aplicacion Smarty Pants.
- Distribucion controlada de dependencias: el repositorio actua como espejo de imagenes base de Alpine 3.23.8 para arm64, evitando dependencias de CDN externas en el momento del arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: arm64/aarch64 (kernel e imagenes compilados para esa arquitectura); no arrancan en x86-64 sin emulacion.
- Almacenamiento: 7,0 GB para el repositorio completo; cada imagen individual requiere su espacio correspondiente, no detallado en la informacion disponible.
- Memoria y CPU: no disponibles; dependen de la carga (compilacion, Chromium) y no se especifican en la model card.
- Virtualizacion: requiere un hipervisor o el ayudante de VM de Smarty Pants con soporte de vsock; no se detalla el hipervisor concreto.
- GPU: no aplica; el propio nombre del repositorio indica trabajos de CPU.
- Opciones de despliegue: integracion en la aplicacion Smarty Pants para macOS mediante su VM helper; no se documenta uso con vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido habitual, ya que el artefacto es un conjunto de imagenes de VM y no un modelo de aprendizaje automatico. Como referencias de infraestructura cabria citar las imagenes oficiales de Alpine Linux 3.23.8 para aarch64 (misma base, sin las capas de codigo, desarrollo y navegador ni los pines de integridad del proyecto), pero no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no puede evaluarse con benchmarks de lenguaje.
- Solo funciona en arm64; en x86-64 requeriria emulacion, con la penalizacion de rendimiento correspondiente.
- La licencia es `other` y cada componente mantiene su propia licencia (GPL-2.0 para linux-virt, BSD-3-Clause y otras para Chromium, licencias individuales de los paquetes Alpine); es necesario revisar cada una antes de redistribuir o usar comercialmente.
- El uso esta ligado al ecosistema Smarty Pants: la aplicacion y su VM helper rechazan ficheros que no coincidan con los pines de `github.com/Howcanio/smarty-pants`, lo que limita su reutilizacion fuera de ese proyecto.
- El repositorio acumula imagenes de ejecuciones anteriores, lo que incrementa el tamano y exige seleccionar el hash correcto.
- No se documentan politicas de sesgo, alucinacion ni limites de contexto porque no aplican; el riesgo relevante es de cadena de suministro (paquetes de terceros) y de aislamiento de la VM.
- No se especifican requisitos minimos de memoria ni CPU, ni garantias de soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smartypantsnet/sp-cpu-images
- Repositorio GitHub del proyecto (pines y scripts de construccion): https://github.com/Howcanio/smarty-pants
- Origen del kernel y netboot de Alpine 3.23.8: https://dl-cdn.alpinelinux.org/alpine/v3.23/releases/aarch64/
- Arbol de paquetes aports de Alpine: https://gitlab.alpinelinux.org/alpine/aports
