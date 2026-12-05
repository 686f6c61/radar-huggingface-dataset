# wozymandias/VIdim

## Resumen

VIdim (ВИдим) 1.0 es una aplicación Android de asistencia visual para personas ciegas y con discapacidad visual parcial, desarrollada por Mladen Milić bajo el identificador wozymandias. La aplicación describe el entorno mediante voz: el usuario apunta con la cámara del teléfono, toca la pantalla y escucha una descripción de lo que tiene delante. Funciona sin conexión tras la configuración inicial, no requiere cuenta de usuario y no envía datos fuera del dispositivo.

Es importante señalar que este repositorio de Hugging Face no contiene pesos de un modelo de IA, sino un espejo de descarga del APK oficial publicado en GitHub. El artefacto principal es VIdim.apk, una aplicación para Android 8.0 o superior, con un tamaño de repositorio de 0,4 GB. El proyecto está etiquetado como accesibilidad, Android, offline y dirigido a personas ciegas o con visión reducida, y declara soporte para serbio (cirílico y latino) e inglés.

La relevancia del proyecto radica en su enfoque de privacidad y funcionamiento offline en un dominio, la asistencia visual, donde tradicionalmente se depende de servicios en la nube. La licencia es GPL-3.0-or-later y el autor lo distribuye de forma gratuita y "tal cual", sin garantía. No se dispone de información sobre la arquitectura interna del modelo de visión-lenguaje que emplea la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | serbio (cirilico y latino) e ingles |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no aplica; el artefacto distribuido es un APK de Android (VIdim.apk) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo de IA subyacente en la documentación disponible. El repositorio de Hugging Face es un espejo de descarga del APK oficial alojado en GitHub, no un repositorio de pesos. La model card no detalla el tipo de red (transformer, MoE, SSM, híbrida), el número de parámetros, el volumen de datos de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La única información técnica disponible se refiere a la aplicación: funciona en Android 8.0 o superior, opera de forma offline tras la primera configuración, no requiere cuenta y no transmite datos fuera del teléfono. El código fuente, la documentación y el SBOM (inventario de componentes de software) se encuentran en el repositorio de GitHub del autor, que es donde debería consultarse cualquier detalle de implementación.

## Capacidades

- Descripción del entorno por voz: el usuario apunta con la cámara del teléfono y la aplicación describe lo que hay delante mediante síntesis de voz.
- Funcionamiento offline tras la configuración inicial: no requiere conexión a internet para operar.
- Privacidad por diseño: no hay cuenta de usuario y nada sale del dispositivo.
- Soporte bilingüe: serbio en escritura cirílica y latina, e inglés.
- Guía por voz durante la instalación y el uso: la aplicación saluda por voz y guía al usuario por todos los pasos.
- Compatibilidad amplia: funciona en cualquier teléfono Android desde la versión 8.0.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, visión detallada, audio u otras capacidades del modelo subyacente.

## Casos de uso

- Asistencia a personas ciegas en la identificación de objetos cotidianos: el usuario apunta con la cámara a un objeto y escucha su descripción, lo que ayuda a reconocer envases, prendas o utensilios en el hogar.
- Orientación en interiores: la aplicación puede describir el entorno inmediato en habitaciones, pasillos o comercios, sirviendo de apoyo en la navegación por espacios conocidos.
- Lectura de información visual del entorno: identificación de carteles, etiquetas o documentos a corta distancia mediante la cámara del teléfono.
- Uso en entornos sin conectividad: al funcionar offline tras la configuración inicial, es adecuada para sótanos, zonas rurales o situaciones con cobertura limitada.
- Privacidad en el uso diario: al no enviar datos fuera del dispositivo ni requerir cuenta, es apropiada para usuarios que no desean que sus imágenes se procesen en la nube.
- Distribución gratuita y auditable: al estar bajo GPL-3.0-or-later con código fuente en GitHub, permite a organizaciones de accesibilidad verificar, adaptar y redistribuir la aplicación.
- Apoyo complementario en tareas de la vida diaria: como ayuda adicional (no sustitutiva) para localizar objetos o entender escenas, siempre junto a bastón, perro guía o acompañante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo: cualquier teléfono Android 8.0 o superior.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; la inferencia se ejecuta en el propio teléfono (CPU, GPU o NPU del dispositivo, sin especificar).
- Cabe en GPU de consumo: no aplica; es una aplicación móvil, no un modelo para servidor.
- Opciones de despliegue: instalación del APK VIdim.apk directamente en el teléfono; el código fuente está en GitHub para compilación propia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Idiomas | Licencia | Distribución | Offline |
|---|---|---|---|---|---|
| VIdim 1.0 | Aplicación Android de asistencia visual | serbio, inglés | GPL-3.0-or-later | APK en HF y GitHub | Sí, tras configuración inicial |
| Be My Eyes | Aplicación de asistencia visual con voluntarios y IA | múltiples | propietaria | App stores | Parcial (funciones con IA en nube) |
| Seeing AI (Microsoft) | Aplicación de asistencia visual | múltiples | propietaria, gratuita | App stores | Parcial |
| Lookout (Google) | Aplicación de asistencia visual | múltiples | propietaria, gratuita | Play Store | Parcial |

No se dispone de datos de benchmarks ni de arquitectura del modelo subyacente de VIdim que permitan una comparación técnica cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La propia model card advierte de que VIdim es una ayuda, no un sustituto del bastón blanco, el perro guía, un acompañante vidente o el propio juicio del usuario.
- No debe usarse como única referencia de seguridad en el tráfico, escaleras o bordes, ni para dosis de medicamentos ni para manejar dinero.
- Se distribuye "tal cual", sin garantía de ningún tipo, de forma gratuita.
- Solo cubre serbio (cirílico y latino) e inglés; otros idiomas no están soportados según la información disponible.
- No se dispone de información sobre sesgos, tasa de alucinación o limitaciones del modelo de visión subyacente.
- La licencia GPL-3.0-or-later permite uso comercial, pero impone obligaciones de copyleft sobre el código derivado.
- El repositorio de Hugging Face es solo un espejo del APK; la fuente autoritativa, el código y el SBOM están en GitHub.
- Verificación de integridad: el autor publica SHA256SUMS y el certificado de firma SHA-256 `80d37133d0d36a7455a260460cd8edadd94698f12f6350398a00317985f76abc`; conviene comprobarlos antes de instalar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wozymandias/VIdim
- Descarga directa del APK: https://huggingface.co/wozymandias/VIdim/resolve/main/VIdim.apk
- Release oficial en GitHub: https://github.com/Wozymandias/VIdim/releases/latest
- Repositorio de código fuente: https://github.com/Wozymandias/VIdim
