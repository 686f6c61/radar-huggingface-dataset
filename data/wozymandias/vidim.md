# wozymandias/VIdim

## Resumen

VIdim (ВИдим) 1.0.1 es una aplicacion Android de accesibilidad para personas ciegas y con baja vision que describe en voz alta el entorno que tiene delante el usuario. El autor es wozymandias (Mladen Milic) y la distribuye como espejo de descarga de su release oficial en GitHub, con codigo fuente, documentacion y SBOM publicados alli. El repositorio de Hugging Face tiene un tamano de 0,7 GB y contiene el APK `VIdim.apk`, no pesos de un modelo de lenguaje en el sentido habitual.

El proyecto resuelve un problema concreto de asistencia visual: apuntar el movil, tocar la pantalla y escuchar una descripcion del entorno. Funciona en modo offline tras la configuracion inicial, no requiere cuenta y no envia datos fuera del dispositivo. Soporta serbio (cirilico y latino) e ingles, y esta etiquetado en Hugging Face con las categorias accessibility, android, blind, visually-impaired, offline y speech recognition.

La relevancia de esta ficha es limitada para el publico de un blog de modelos de IA: no se trata de un modelo con pesos publicados, arquitectura documentada ni benchmarks, sino de un paquete de aplicacion con una licencia copyleft (GPL-3.0-or-later). La informacion disponible no permite caracterizar el modelo de vision o reconocimiento que usa internamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es una aplicacion Android, no se documenta el modelo interno) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | serbio (cirilico y latino) e ingles |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible; el artefacto publicado es un APK de Android (`VIdim.apk`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo de vision, el motor de reconocimiento de voz ni los datos de entrenamiento en la documentacion disponible. La model card describe unicamente el producto: una aplicacion Android que funciona offline tras la primera configuracion, sin cuentas ni envio de datos al exterior. El repositorio tiene 0,7 GB, lo que sugiere que el APK empaqueta los modelos necesarios para la inferencia local, pero no se detalla su naturaleza, tamano en parametros ni cuantizacion.

Tampoco se documenta el proceso de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda la documentacion tecnica adicional (fuente, SBOM) se remite al repositorio de GitHub del autor.

## Capacidades

- Descripcion por voz del entorno en tiempo real: el usuario apunta el movil, toca la pantalla y escucha una descripcion de lo que tiene delante.
- Funcionamiento offline tras la configuracion inicial, sin cuenta y sin salida de datos del dispositivo.
- Soporte de dos idiomas: serbio en alfabeto cirilico y latino, e ingles.
- Guia por voz durante la instalacion y la configuracion inicial de la aplicacion.
- Compatibilidad con Android 8.0 y versiones posteriores.
- Verificacion de integridad de la descarga mediante `SHA256SUMS` y certificado de firma SHA-256 publicado.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio bidireccional mas alla de la salida por voz descrita.

## Casos de uso

- Asistencia a personas ciegas o con baja vision en tareas cotidianas de identificacion del entorno: el usuario apunta el movil y obtiene una descripcion hablada, con inferencia local que evita depender de conectividad.
- Uso en entornos sin cobertura o con conectividad intermitente: al funcionar offline tras el primer arranque, la aplicacion sigue operativa en transporte publico, zonas rurales o interiores sin red.
- Privacidad en espacios sensibles: al no requerir cuenta ni enviar datos fuera del telefono, es adecuada para uso en el hogar o en entornos donde el usuario no quiere que las imagenes salgan del dispositivo.
- Instalacion asistida por voz para usuarios con discapacidad visual: la aplicacion guia por voz el proceso de instalacion desde el APK, incluida la habilitacion de fuentes desconocidas y la confirmacion de Play Protect.
- Despliegue en dispositivos de gama media o antiguos: al soportar Android 8.0 en adelante, puede instalarse en telefonos que ya no reciben actualizaciones del fabricante.
- Verificacion de integridad en distribucion fuera de tienda: el autor publica sumas SHA-256 y el certificado de firma, lo que permite a organizaciones o usuarios avanzados comprobar que el APK descargado coincide con el release oficial de GitHub.
- Integracion en programas de accesibilidad de ONG o administraciones: al ser software libre bajo GPL-3.0-or-later, se puede auditar, redistribuir y adaptar a otros idiomas o contextos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo Android con version 8.0 o superior; no se especifican requisitos minimos de RAM, CPU ni GPU.
- El repositorio ocupa 0,7 GB, por lo que se necesita al menos ese espacio libre para descargar el APK y algo mas para la instalacion y los datos de la aplicacion.
- No se documenta el uso de aceleracion por GPU, NPU ni DSP, ni el consumo de memoria en ejecucion.
- No se documentan opciones de despliegue en servidor (vLLM, llama.cpp, Ollama, TGI): el artefacto es una aplicacion movil, no un modelo servible.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (aplicaciones Android de asistencia visual offline) ni datos que permitan establecer una comparacion tecnica con alternativas.

## Limitaciones y advertencias

- La propia model card advierte de que VIdim es una ayuda y no sustituye al baston blanco, al perro guia, a un acompanante vidente ni al propio juicio del usuario.
- No debe usarse como unica fuente de seguridad en trafico, escaleras o bordes, ni para dosis de medicamentos ni para manejar dinero.
- La aplicacion se distribuye fuera de Google Play, por lo que Android mostrara el aviso de fuente desconocida y Play Protect puede pedir confirmacion adicional; esto es esperable pero incrementa el riesgo de instalar APKs manipulados si no se verifica la firma.
- La licencia GPL-3.0-or-later es copyleft: cualquier redistribucion o modificacion debe mantenerse bajo la misma licencia y publicar el codigo fuente, lo que puede ser una restriccion para integraciones propietarias.
- El software se ofrece "tal cual", sin garantia, y de forma gratuita.
- Solo se soportan serbio (cirilico y latino) e ingles; no hay informacion sobre el comportamiento con otros idiomas.
- No se documenta el modelo interno, por lo que no es posible evaluar sesgos, tasa de alucinacion, precision de la descripcion ni limites de contexto o de escena.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y el autor remite a GitHub como fuente canonica; conviene verificar que el espejo este sincronizado con el release oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wozymandias/VIdim
- Descarga directa del APK: https://huggingface.co/wozymandias/VIdim/resolve/main/VIdim.apk
- Release oficial en GitHub: https://github.com/Wozymandias/VIdim/releases/latest
- Repositorio de codigo fuente en GitHub: https://github.com/Wozymandias/VIdim
